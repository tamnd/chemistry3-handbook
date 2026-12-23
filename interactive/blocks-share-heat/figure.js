/* P3, chapter 1: warm water in a thin metal cup shares heat with cold water around it. The reader sets both masses and the time; see
   figure.yaml. The flow is proportional to the difference of the temperatures. The colours are those of figs/P3/_p3_01.py. */
chbFigure("blocks-share-heat", (function () {
  var W = 400, H = 240, A = 50, B = 20, TAU = 2.5, C = 4.18, WARM = "#BE123C", COLD = "#1D4ED8";
  var X0 = 176, X1 = 380, Y0 = 200, Y1 = 30;

  function X(min) { return X0 + (X1 - X0) * min / 12; }
  function Y(c) { return Y0 - (Y0 - Y1) * (c - 15) / 40; }
  function end(v) { return (v.warm * A + v.cold * B) / (v.warm + v.cold); }
  function at(v, min) { var e = end(v), f = Math.exp(-min / TAU); return [e + (A - e) * f, e + (B - e) * f]; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = at(v, v.time);
      return {
        a: s[0], b: s[1], heat: v.cold * C * (s[1] - B) / 1000,
        say: v.time === 0 ? "start" : v.time < 10 ? "flows" : v.warm === v.cold ? "middle" : "heavy"
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], up = [], down = [], i, s;
      // The cup: its width and that of the water around it grow with the masses.
      var cw = 24 + 0.1 * v.warm, bw = cw + 28 + 0.08 * v.cold, mid = 74, flow = (m.a - m.b) / 30;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + t.f2(mid - bw / 2 - 7) + '" y="66" width="' + t.f2(bw + 14) + '" height="124" fill="#6B7280" fill-opacity="0.25"/>');
      out.push('<rect x="' + t.f2(mid - bw / 2) + '" y="66" width="' + t.f2(bw) + '" height="117" fill="' + COLD + '" fill-opacity="0.25"/>');
      out.push('<rect class="bg" x="' + t.f2(mid - cw / 2) + '" y="66" width="' + t.f2(cw) + '" height="92"/>');
      out.push('<rect x="' + t.f2(mid - cw / 2) + '" y="66" width="' + t.f2(cw) + '" height="92" fill="' + WARM + '" fill-opacity="0.25" stroke-width="2" ' + ink("stroke", "#374151") + "/>");
      if (flow > 0.02) [-1, 1].forEach(function (d) {
        var x = mid + d * (cw / 2 - 5), y = mid + d * (cw / 2 + 9), w = t.f2(1 + 4 * flow);
        out.push('<line x1="' + t.f2(x) + '" y1="112" x2="' + t.f2(y) + '" y2="112" stroke-width="' + w + '" ' + ink("stroke", WARM) + "/>");
        out.push('<polygon points="' + t.f2(y + d * 7) + ",112 " + t.f2(y) + ",106 " + t.f2(y) + ',118" ' + ink("fill", WARM) + "/>");
      });
      out.push(text("num", mid, 88, v.warm + " g"));
      out.push(text("num", mid, 174, v.cold + " g"));
      out.push(text("lab", mid, 208, vi ? "xốp cách nhiệt" : "foam outside"));
      [20, 30, 40, 50].forEach(function (c) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(c)) + '" x2="' + X1 + '" y2="' + t.f2(Y(c)) + '"/>');
        out.push(text("num", X0 - 6, Y(c) + 3.5, c, "end"));
      });
      [0, 3, 6, 9, 12].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, x)); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X0 + 8, Y1 - 10, vi ? "nhiệt độ (°C)" : "temperature (°C)", "start"));
      out.push(text("lab", X1 + 8, Y0 + 32, vi ? "thời gian (min)" : "time (min)", "end"));
      for (i = 0; i <= 48; i++) { s = at(v, i / 4); up.push(t.f2(X(i / 4)) + "," + t.f2(Y(s[0]))); down.push(t.f2(X(i / 4)) + "," + t.f2(Y(s[1]))); }
      out.push('<polyline fill="none" stroke-width="2.2" ' + ink("stroke", WARM) + ' points="' + up.join(" ") + '"/>');
      out.push('<polyline fill="none" stroke-width="2.2" stroke-dasharray="5 3" ' + ink("stroke", COLD) + ' points="' + down.join(" ") + '"/>');
      out.push('<circle class="dot-a" r="4.5" cx="' + t.f2(X(v.time)) + '" cy="' + t.f2(Y(m.a)) + '"/>');
      out.push('<circle class="dot-b" r="4.5" cx="' + t.f2(X(v.time)) + '" cy="' + t.f2(Y(m.b)) + '"/>');
      return out.join("");
    }
  };
})());
