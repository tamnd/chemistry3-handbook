/* O3, chapter 8: the rest gets richer in carbon-13. The still picture is figs/O3/o3-08-the-rest-gets-richer.py. */
chbFigure("kie-run-to-the-end", (function () {
  var W = 460, H = 280, X0 = 48, X1 = 300, Y0 = 232, Y1 = 40, START = 1070 / 98930, GREY = "#6B7280", HEAVY = "#86198F";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, extra) {
    return "<line " + extra + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  function X(f) { return X0 + (X1 - X0) * f; }
  function Y(r) { return Y0 - (Y0 - Y1) * (r - 1) / 0.25; }
  function rich(kie, f) { return Math.pow(1 - f, 1 / kie - 1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = rich(v.kie, v.part / 100), a = START * r;
      return { rich: r, count: 100000 * a / (1 + a), say: v.kie === 1 ? "none" : v.part === 0 ? "start" : v.part < 90 ? "half" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, pts = [], f = v.part / 100;
      for (i = 0; i <= 5; i++) out.push(line(X0, Y(1 + i / 20), X1, Y(1 + i / 20), 'class="grid"'), text("num", X0 - 7, Y(1 + i / 20) + 4, t.num(1 + i / 20, 2), "end"));
      for (i = 0; i <= 5; i++) out.push(line(X(i / 5), Y0, X(i / 5), Y1, 'class="grid"'), text("num", X(i / 5), Y0 + 16, t.num(20 * i, 0)));
      out.push(line(X0, Y0, X1 + 6, Y0, 'class="axis"'), line(X0, Y0, X0, Y1 - 6, 'class="axis"'));
      for (i = 0; i <= 198; i++) pts.push(X(i / 200).toFixed(2) + "," + Y(rich(v.kie, i / 200)).toFixed(2));
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", HEAVY) + ' points="' + pts.join(" ") + '"/>');
      out.push('<circle cx="' + t.f2(X(f)) + '" cy="' + t.f2(Y(m.rich)) + '" r="5" ' + ink("fill", HEAVY) + "/>");
      out.push(text("lab", X0 - 4, Y1 - 14, '<tspan class="it">R</tspan>/<tspan class="it">R</tspan><tspan dy="3" font-size="75%">0</tspan>', "start"), text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "phần đã phản ứng, %" : "part that has reacted, %"));
      // two lines of a spectrum: a place where nothing happens, and the busy place
      out.push(line(326, Y0, 452, Y0, 'class="axis"'), line(360, Y0, 360, Y0 - 150, 'stroke-width="4" ' + ink("stroke", GREY)), line(420, Y0, 420, Y0 - 150 * m.rich, 'stroke-width="4" ' + ink("stroke", HEAVY)));
      out.push(line(360, Y0 - 150, 440, Y0 - 150, 'stroke-width="1" stroke-dasharray="2 4" ' + ink("stroke", GREY)));
      out.push(text("num", 360, Y0 - 157, t.num(1, 3)), text("num", 420, Y0 - 150 * m.rich - 7, t.num(m.rich, 3)));
      out.push(text("lab", 389, 20, vi ? "hai vạch của phổ" : "two lines of a spectrum"));
      out.push(text("lab", 360, Y0 + 18, vi ? "vạch so" : "reference"), text("lab", 420, Y0 + 36, vi ? "phản ứng" : "busy place", "middle", ink("fill", HEAVY)));
      return out.join("");
    },
  };
})());
