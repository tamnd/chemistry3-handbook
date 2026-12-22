/* S13, chapter 4: three ions of different mass in one magnet, and one slit. You set the magnet. See figure.yaml. The colours are
   those of the chapter (figs/S13/_s13_04.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("ions-in-flight", (function () {
  var W = 400, H = 232, X0 = 78, Y0 = 34, R = 150, SLIT = 6, RIGHT = 312, FLOOR = Y0 + R;
  var IONS = [[12, "#0F6868", "light", 0.62], [20, "#1D4ED8", "middle", 0.82], [28, "#B45309", "heavy", 0.6]];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function radius(m, b) { return R * Math.sqrt(m / 20) / (b / 100); }
  function turn(r) { return Math.acos(1 - R / r); }
  function lands(m, b) { var r = radius(m, b); return r * Math.sin(turn(r)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var say = "none";
      IONS.forEach(function (p) { if (Math.abs(lands(p[0], v.b) - R) <= SLIT) say = p[2]; });
      return { mass: 20 * v.b * v.b / 10000, say: say };
    },
    draw: function (v, m, t) {
      var out = [], s = X0 + R;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="12" width="' + (RIGHT - X0) + '" height="' + (FLOOR - 12) + '" style="fill:var(--ink, #1a1a1a);fill-opacity:0.07"/>');
      out.push('<line x1="10" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y0 + '" style="stroke:var(--ink, #1a1a1a);stroke-width:2"/>');
      IONS.forEach(function (p) {
        var r = radius(p[0], v.b), end = turn(r), through = m.say === p[2], d = "M" + X0 + "," + Y0, k, a, at = p[3] * end;
        for (k = 1; k <= 40; k++) {
          a = end * k / 40;
          d += " L" + (X0 + r * Math.sin(a)).toFixed(2) + "," + (Y0 + r * (1 - Math.cos(a))).toFixed(2);
        }
        if (through) d += " v26";
        out.push('<path d="' + d + '" style="fill:none;stroke-width:2;' + ink("stroke", p[1]) + '"/>');
        out.push('<circle cx="' + (X0 + r * Math.sin(at)).toFixed(2) + '" cy="' + (Y0 + r * (1 - Math.cos(at))).toFixed(2) + '" r="11" style="fill:var(--paper, #fff);stroke-width:1.6;' + ink("stroke", p[1]) + '"/>');
        out.push(text("num", X0 + r * Math.sin(at), Y0 + r * (1 - Math.cos(at)) + 4, String(p[0])));
      });
      [[X0, s - SLIT], [s + SLIT, RIGHT]].forEach(function (p) {
        out.push('<line x1="' + p[0] + '" y1="' + FLOOR + '" x2="' + p[1] + '" y2="' + FLOOR + '" style="stroke:var(--ink, #1a1a1a);stroke-width:4"/>');
      });
      out.push(text("lab", s, H - 8, t.num(m.mass, 1) + " u"));
      return out.join("");
    },
  };
})());
