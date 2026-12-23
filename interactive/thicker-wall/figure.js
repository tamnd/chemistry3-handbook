/* Q1, chapter 2: an electron with 1 eV and a wall of 5 eV whose thickness changes; see figure.yaml. */
chbFigure("thicker-wall", (function () {
  var W = 460, H = 240, X0 = 14, NM = 132, FAR = -1.5, MID = 128, UP = 46, C = 0.0380998, E = 1, WALL = 5, K = Math.sqrt(E / C), Q = Math.sqrt((WALL - E) / C);
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function through(d) { return 1 / (1 + WALL * WALL * Math.pow(Math.sinh(Q * d), 2) / (4 * E * (WALL - E))); }
  // The real part of the wave, at the moment when a crest is at the far side of the wall. A wave that comes in has the height 1.
  function height(d, x) {
    var y = x < 0 ? Math.cosh(Q * d) * Math.cos(K * x) - Q / K * Math.sinh(Q * d) * Math.sin(K * x) : x < d ? Math.cosh(Q * (x - d)) : Math.cos(K * (x - d));
    return y * Math.sqrt(through(d));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = through(v.thick);
      return { many: 1e5 * s, share: s, say: v.thick === 0 ? "none" : s > 0.02 ? "thin" : "thick" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, pts = "";
      function px(x) { return X0 + NM * (x - FAR); }
      if (v.thick > 0) out += '<rect fill-opacity="0.25" ' + ink("fill", "#475569") + ' x="' + t.f2(px(0)) + '" y="28" width="' + t.f2(NM * v.thick) + '" height="190"/>' + text("num", px(v.thick / 2), 20, vi ? "tường" : "wall");
      out += line("axis", X0, MID, W - 14, MID);
      for (i = 0; i <= 640; i++) { x = FAR + i * 3.27 / 640; pts += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(MID - UP * height(v.thick, x)); }
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>';
      out += line("axis", px(1.24), 212, px(1.74), 212) + line("axis", px(1.24), 208, px(1.24), 216) + line("axis", px(1.74), 208, px(1.74), 216) + text("num", px(1.49), 230, "0" + (vi ? "," : ".") + "5 nm");
      return out + text("num", X0, 230, vi ? "electron đi tới từ bên trái" : "electrons come from the left", "start");
    },
  };
})());
