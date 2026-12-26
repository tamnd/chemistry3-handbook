/* T1, chapter 8: two handles, and what comes out of the tap: how much and how warm; see figure.yaml. */
chbFigure("enf-tap-slider", (function () {
  var W = 460, H = 280, HOT = "#C2255C", COLD = "#1F6FB8", MIX = "#7C3AED", TH = 60, TC = 10, K = 13, X0 = 268, X1 = 436, Y0 = 220, Y1 = 40;
  function text(x, y, s, side, colour, size) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:' + (size || 12) + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function rect(x, y, w, h, colour) { return '<rect x="' + x.toFixed(1) + '" y="' + y + '" width="' + w.toFixed(1) + '" height="' + h + '" fill="' + colour + '" fill-opacity="0.45" stroke="' + colour + '" stroke-width="1.2"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var flow = v.hot + v.cold, temp = (TH * v.hot + TC * v.cold) / flow;
      return { flow: flow, share: 100 * v.hot / flow, temp: temp, say: temp < 34 ? "cool" : temp <= 41 ? "good" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', M = 118;
      function num(x, d) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
      out += text(62, 18, vi ? "nóng, 60 °C" : "hot, 60 °C", "middle", HOT) + text(176, 18, vi ? "lạnh, 10 °C" : "cold, 10 °C", "middle", COLD);
      out += rect(62 - v.hot * K / 2, 26, v.hot * K, 74, HOT) + rect(176 - v.cold * K / 2, 26, v.cold * K, 74, COLD);
      out += '<path class="axis" d="' + (v.hot ? "M62 104 L62 118 L" + M + " 118 " : "") + "M176 104 L176 118 L" + M + " 118 L" + M + ' 130" fill="none"/>';
      out += rect(M - m.flow * K / 2, 134, v.hot * K, 90, HOT) + rect(M - m.flow * K / 2 + v.hot * K, 134, v.cold * K, 90, COLD);
      out += text(M, 244, num(m.flow, 1) + (vi ? " kg mỗi phút" : " kg in a minute")) + text(M, 266, num(m.temp, 1) + " °C", "middle", MIX, 15);
      [0, 20, 40, 60].forEach(function (a) { var y = Y0 - (Y0 - Y1) * a / 70; out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + y.toFixed(1) + '" y2="' + y.toFixed(1) + '" style="stroke-opacity:' + (a ? 0.2 : 1) + '"/>' + text(X0 - 5, y + 4, String(a), "end"); });
      function at(share, temp) { return [X0 + (X1 - X0) * share / 100, Y0 - (Y0 - Y1) * temp / 70]; }
      var a = at(0, TC), b = at(100, TH), p = at(m.share, m.temp);
      out += '<line x1="' + a[0] + '" y1="' + a[1].toFixed(1) + '" x2="' + b[0] + '" y2="' + b[1].toFixed(1) + '" stroke="#6B7280" stroke-width="1.6"/>';
      out += '<circle cx="' + a[0] + '" cy="' + a[1].toFixed(1) + '" r="5" fill="' + COLD + '"/><circle cx="' + b[0] + '" cy="' + b[1].toFixed(1) + '" r="5" fill="' + HOT + '"/>';
      out += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="7" fill="' + MIX + '"/>';
      out += text(X0 - 20, 22, vi ? "nhiệt độ, °C" : "temperature, °C", "start") + text((X0 + X1) / 2, Y0 + 34, vi ? "phần nước nóng, %" : "share of the hot water, %");
      return out + text(X0, Y0 + 17, "0") + text(X1, Y0 + 17, "100");
    },
  };
})());
