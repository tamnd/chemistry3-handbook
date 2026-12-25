/* P6, chapter 10: an atom, the ball with the radius d that is closed to the centre of a second atom, and the second atom on a
   ring around the first; see figure.yaml. The view has no perspective, so all lengths keep their scale. */
chbFigure("ball-that-keeps-out", (function () {
  var W = 440, H = 340, CX = W / 2, CY = H / 2, D = 82, RAD = Math.PI / 180, WAY = "#1D4ED8", RED = "#BE123C", GREY = "#57606B";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function place(p, v) {                                        // x to the right, y up, z to the reader
    var a = v.turn * RAD, b = v.tilt * RAD, x = p[0] * Math.cos(a) + p[2] * Math.sin(a), z = p[2] * Math.cos(a) - p[0] * Math.sin(a);
    return { x: CX + D * x, y: CY - D * (p[1] * Math.cos(b) - z * Math.sin(b)), z: p[1] * Math.sin(b) + z * Math.cos(b) };
  }
  function ball(p, r, hex, opacity) {
    return '<circle cx="' + p.x.toFixed(2) + '" cy="' + p.y.toFixed(2) + '" r="' + r + '" style="fill:' + hex + ";fill-opacity:" + opacity + ";stroke:" + ink(hex) + ';stroke-width:1.6"/>';
  }
  function ring(v, up) {                                        // a circle on the closed ball, its far half dotted
    var near = "", far = "", i, a, p, q;
    for (i = 0; i < 72; i++) {
      a = [5 * i * RAD, 5 * (i + 1) * RAD].map(function (s) { return place(up ? [Math.cos(s), Math.sin(s), 0] : [Math.cos(s), 0, Math.sin(s)], v); });
      p = a[0]; q = a[1];
      if (p.z + q.z < 0) { if (i % 2) far += "M" + p.x.toFixed(2) + " " + p.y.toFixed(2) + "L" + q.x.toFixed(2) + " " + q.y.toFixed(2); }
      else near += "M" + p.x.toFixed(2) + " " + p.y.toFixed(2) + "L" + q.x.toFixed(2) + " " + q.y.toFixed(2);
    }
    return '<path d="' + (near + far) + '" style="fill:none;stroke:' + ink(GREY) + ';stroke-width:1"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { gap: v.far - 1, room: 8, say: v.far < 0.995 ? "closed" : v.far < 1.005 ? "touch" : "free" }; },
    draw: function (v, m, t) {
      var first = place([0, 0, 0], v), a = v.around * RAD, second = place([v.far * Math.cos(a), 0, v.far * Math.sin(a)], v), bad = m.say === "closed";
      var closed = ball(first, D, "#6B7280", 0.2) + ring(v, false) + ring(v, true), one = ball(first, D / 2, WAY, 0.55), two = ball(second, D / 2, RED, 0.5);
      var line = '<line x1="' + t.f2(first.x) + '" y1="' + t.f2(first.y) + '" x2="' + t.f2(second.x) + '" y2="' + t.f2(second.y) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.8"/>';
      var dots = [first, second].map(function (p) { return '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="3" style="fill:var(--ink, #1a1a1a)"/>'; }).join("");
      if (bad) line += '<path d="M' + t.f2(second.x - 9) + " " + t.f2(second.y - 9) + "l18 18m0 -18l-18 18" + '" style="stroke:' + ink(RED) + ';stroke-width:3;fill:none"/>';
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + (second.z < 0 ? two + closed + one : closed + one + two) + line + dots;
    }
  };
})());
