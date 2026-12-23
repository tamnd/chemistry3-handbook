/* I1, chapter 8: two double bonds or four single bonds, to scale. The free atoms stand at the top. See figure.yaml. */
chbFigure("molecule-or-frame", (function () {
  var W = 440, H = 300, TOP = 30, K = 0.108, UP = "#B45309", GREY = "#6B7280", E = "#D9CDA9", O = "#C30503";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at) { return '<text class="lab" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function rung(a, b, y) { return '<line x1="' + a + '" y1="' + y.toFixed(1) + '" x2="' + b + '" y2="' + y.toFixed(1) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:2.4"/>'; }
  function ball(x, y, r, c) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + c + '" stroke="#1a1a1a" stroke-width="0.8"/>'; }
  function stick(x, y, u, v) { return '<line x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + u.toFixed(1) + '" y2="' + v.toFixed(1) + '" style="stroke:var(--ink, #1a1a1a);stroke-opacity:0.6;stroke-width:2"/>'; }
  function fall(x, y, wins) {
    var c = wins ? UP : GREY, w = wins ? 6 : 2.6;
    return '<line x1="' + x + '" y1="' + TOP + '" x2="' + x + '" y2="' + (y - 9).toFixed(1) + '" style="stroke-width:' + w + ";" + ink("stroke", c) + '"/>' +
      '<polygon points="' + x + "," + y.toFixed(1) + " " + (x - 6) + "," + (y - 10).toFixed(1) + " " + (x + 6) + "," + (y - 10).toFixed(1) + '" style="stroke:none;' + ink("fill", c) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 2 * v.double, b = 4 * v.single;
      return { molecule: a, frame: b, gap: a - b, say: Math.abs(a - b) <= 60 ? "near" : a > b ? "molecule" : "frame" };
    },
    draw: function (v, m, t) {
      var y = TOP + K * m.molecule, z = TOP + K * m.frame, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x;
      out.push(rung(20, W - 20, TOP), word(W / 2, TOP - 10, "E + 2 O", "middle"));
      out.push(fall(60, y, m.say === "molecule"), rung(30, 200, y), word(74, (TOP + y) / 2 + 4, "2 × " + t.num(v.double, 0) + " = " + t.num(m.molecule, 0)));
      out.push(fall(270, z, m.say === "frame"), rung(240, 410, z), word(284, (TOP + z) / 2 + 4, "4 × " + t.num(v.single, 0) + " = " + t.num(m.frame, 0)));
      y += 22; z += 22;
      out.push(stick(80, y - 3, 150, y - 3), stick(80, y + 3, 150, y + 3), ball(80, y, 9, O), ball(115, y, 11, E), ball(150, y, 9, O));
      out.push(stick(258, z, 392, z));
      for (i = 0; i < 2; i++) { x = 292 + 66 * i; out.push(stick(x, z - 17, x, z + 17), ball(x, z, 11, E)); }
      for (i = 0; i < 3; i++) out.push(ball(259 + 66 * i, z, 9, O));
      return out.join("");
    }
  };
})());
