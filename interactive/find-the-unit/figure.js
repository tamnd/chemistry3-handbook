/* P1, chapter 4: the charges of one drop on a comb, and the misfit of the unit; see figure.yaml. The colours are those of
   the chapter (figs/P1/_p1_04.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("find-the-unit", (function () {
  var W = 400, H = 236, NEG = "#2B6CB0", POS = "#B45309", METAL = "#6B7280";
  var DROP = [19.66, 24.6, 29.62, 34.47, 39.38, 44.42, 49.41, 53.91, 59.12, 63.68, 68.65, 78.34, 83.22];
  var X0 = 34, X1 = 386, KC = (X1 - X0) / 88, YC = 52;             // the comb
  var YB = 208, YT = 92, KU = (X1 - X0) / 10, KM = (YB - YT) / 0.42;  // the graph

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function off(q, u) { return Math.abs(q / u - Math.round(q / u)); }
  function misfit(u) {
    var s = 0;
    DROP.forEach(function (q) { s += off(q, u) * off(q, u); });
    return Math.sqrt(s / DROP.length);
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = misfit(v.u), near = DROP.filter(function (q) { return off(q, v.u) < 0.18; }).length;
      var say = m < 0.06 ? "found" : m < 0.1 && v.u < 3 ? "half" : m < 0.2 ? "close" : "far";
      return { misfit: m, near: near, say: say };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n, x, u, pts = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the comb and the charges on it
      out.push('<line x1="' + X0 + '" y1="' + YC + '" x2="' + X1 + '" y2="' + YC + '" stroke-width="1.4" ' + ink("stroke", METAL) + "/>");
      for (n = 0; n * v.u <= 88; n++) {
        x = t.f2(X0 + n * v.u * KC);
        out.push('<line x1="' + x + '" y1="' + YC + '" x2="' + x + '" y2="' + (YC - 18) + '" stroke-width="1" ' + ink("stroke", METAL) + "/>");
        if (n && (v.u >= 4 || n % 5 === 0)) out.push(text("num", x, YC + 13, n));
      }
      DROP.forEach(function (q) {
        var good = off(q, v.u) < 0.18;
        out.push('<circle r="3.4" cx="' + t.f2(X0 + q * KC) + '" cy="' + (YC - 25) + '" stroke-width="1.3" ' +
          (good ? ink("fill", NEG) : 'fill-opacity="0" ' + ink("stroke", POS)) + "/>");
      });
      // the misfit against the unit
      out.push('<line class="axis" x1="' + X0 + '" y1="' + YB + '" x2="' + X1 + '" y2="' + YB + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + YB + '" x2="' + X0 + '" y2="' + YT + '"/>');
      for (n = 2; n <= 12; n++) out.push(text("num", X0 + (n - 2) * KU, YB + 13, n));
      [0, 0.1, 0.2, 0.3, 0.4].forEach(function (y) {
        if (y) out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(YB - y * KM) + '" x2="' + X1 + '" y2="' + t.f2(YB - y * KM) + '"/>');
        out.push(text("num", X0 - 5, t.f2(YB - y * KM + 3.5), y ? y.toFixed(1) : "0", "end"));
      });
      for (u = 200; u <= 1200; u += 2) pts.push(t.f2(X0 + (u / 100 - 2) * KU) + "," + t.f2(YB - misfit(u / 100) * KM));
      out.push('<polyline fill="none" stroke-width="1.3" ' + ink("stroke", NEG) + ' points="' + pts.join(" ") + '"/>');
      x = t.f2(X0 + (v.u - 2) * KU);
      out.push('<line class="ref" x1="' + x + '" y1="' + YB + '" x2="' + x + '" y2="' + YT + '"/>');
      out.push('<circle r="4.5" ' + ink("fill", POS) + ' cx="' + x + '" cy="' + t.f2(YB - m.misfit * KM) + '"/>');
      out.push(text("lab", X0 + 4, YT - 6, vi ? "độ lệch" : "misfit", "start"));
      out.push(text("lab", X1, YB + 25, vi ? "độ lớn của đơn vị" : "size of the unit", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
