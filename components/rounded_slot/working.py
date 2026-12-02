"""Native rim fillets for the plate catalogue's semicircular-ended strips."""
from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import patch


def slot_outline(component):
    """Use a slot sketch at the limiting radius where the box fillets meet."""
    if isinstance(component, list):
        return [slot_outline(item) for item in component]
    if "objects" not in component:
        return component
    intent = component.get("intent", {})
    if intent.get("shape") == "oobb_rounded_rectangle_rounded":
        x, y, depth = intent["size"]
        radius = intent["radius"]
        if x != y and min(x, y) == 2 * radius:
            slot = dict(type="positive", shape="slot", width=abs(x - y), r=radius,
                        h=depth, rot=[0, 0, 90 if y > x else 0],
                        intent=dict(intent, shape="slot"))
            return dict(component, objects=[slot])
        return component
    return dict(component, objects=slot_outline(component["objects"]))


@contextmanager
def rounded_slot_support():
    """Extend the helper's straight-sided slot within this project's CAD worker."""
    from oobb_solidcraft._loader import load
    from oobb_solidcraft import pipeline

    slot = load("slot")
    lower_slot = slot.lower
    compile_thing = pipeline.compile_thing
    deferred_rims = []

    def lower(geometry, *, context, feature, stem, body, sketch):
        rim = geometry["intent"].get("radius_rounded")
        if rim is None:
            return lower_slot(geometry, context=context, feature=feature, stem=stem, body=body, sketch=sketch)

        def parameter(name, value, source):
            # The through-holes and outer extrusion share one thickness parameter.
            if name == stem + "_depth":
                name = "plate_thickness"
            return context.parameter(name, value, source)

        bodies = lower_slot(geometry, context=SimpleNamespace(emit=context.emit, parameter=parameter),
                            feature=feature, stem=stem, body=body, sketch=sketch)
        source = geometry["source_id"]
        rim_parameter = context.parameter(stem + "_rim_radius", rim, source)
        feature["parameters"]["rim_radius"] = rim_parameter
        radius = geometry["radius"]
        edges = [[0, radius, z] for z in (0, geometry["height"])]
        intent = geometry["intent"]
        # Drill the plain extrusion first. Cutting a fully filleted strip can
        # trigger a displaced Boolean retry on long arrays of through-holes.
        if (not context.thing["effective_parameters"].get("prepare_print")
                and intent.get("pos", [0, 0, 0]) == [0, 0, 0]
                and intent.get("rot", [0, 0, 0]) == [0, 0, 0]
                and not any(intent.get("rot_" + axis) for axis in "xyz")):
            if intent["size"][1] > intent["size"][0]:
                edges = [[-y, x, z] for x, y, z in edges]
            deferred_rims.append((context, body, edges, rim_parameter, source, stem))
        else:
            context.named("solid.fillet", dict(body=body, edges=edges, radius=rim_parameter), source, stem + "_rim")
        return bodies

    def compile_plate(thing):
        deferred_rims.clear()
        plan = compile_thing(dict(thing, components=slot_outline(thing["components"])))
        for context, body, edges, radius, source, stem in deferred_rims:
            context.named("solid.fillet", dict(body=body, edges=edges, radius=radius), source, stem + "_rim")
        plan["tree"] = reference_rims(plan["tree"])
        return plan

    with patch.object(slot, "lower", lower), patch.object(pipeline, "compile_thing", compile_plate):
        yield


def reference_rims(node):
    """Describe the independent reference with the helper's analytic primitives."""
    from oobb_solidcraft.geometry import operation, transform

    if node["op"] != "solid":
        return dict(node, children=[reference_rims(child) for child in node["children"]])
    geometry = node["value"]
    rim = geometry["intent"].get("radius_rounded")
    if geometry["kind"] != "slot" or rim is None:
        return node

    radius, span, depth = (geometry[key] for key in ("radius", "length", "height"))
    core = radius - rim

    def solid(kind, pos, rot=None, **values):
        value = dict(geometry, kind=kind, **values)
        return transform(operation("solid", value=value), dict(pos=pos, rot=rot or [0, 0, 0]))

    pieces = [solid("slot", [0, 0, 0], radius=core)]
    if depth > 2 * rim:
        pieces.append(solid("slot", [0, 0, rim], height=depth - 2 * rim))
    for z in sorted({rim, depth - rim}):
        for side in (-1, 1):
            pieces.append(solid("torus", [side * span / 2, 0, z], major=core, minor=rim))
            pieces.append(solid("cylinder", [-span / 2, side * core, z], [0, 90, 0], radius=rim, height=span))
    return operation("union", *pieces)
