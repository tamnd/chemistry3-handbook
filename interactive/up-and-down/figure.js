/* F1, chapter 1: D, the viscosity and the length k_B T/(viscosity D) of water, each against its value at 0 °C on a logarithmic ruler. */
chbFigure("up-and-down", (function () {
  var W = 440, H = 280, NUMBER = "#2F6690", UNIT = "#B3471B", WHOLE = "#0F6868", X0 = 44, Y0 = 244, WIDE = 274, KB = 1.380649e-23;
  var D = [1.130, 1.536, 2.022, 2.590, 3.240, 3.968, 4.772, 5.646, 6.582, 7.578, 8.623];
  function thick(t) {
    var x = (t + 273.15) / 300;
    return 1e-3 * (280.68 * Math.pow(x, -1.9) + 511.45 * Math.pow(x, -7.7) + 61.131 * Math.pow(x, -19.6) + 0.45903 * Math.pow(x, -40));
  }
  function row(t) { var d = D[Math.round(t / 10)], n = thick(t); return [d, n, KB * (t + 273.15) / (n * d * 1e-12) * 1e9]; }
  function px(t) { return X0 + WIDE * t / 100; }
  function py(r) { return Y0 - 104 - 33 * Math.log(r) / Math.LN2; }
  function word(x, y, s, colour, anchor) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '" style="' + (colour ? "fill:" + colour + ";" : "") + 'font-size:14px">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, wide) {
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" style="stroke:' + colour + ";stroke-width:" + wide + '"/>';
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "t" },
    model: function (v) {
      var r = row(v.t);
      return { d: r[0], eta: Math.round(r[1] * 1000) / 1000, length: Math.round(r[2] * 100) / 100, say: v.t === 0 ? "start" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", zero = row(0), now = row(v.t), k, i, d, r;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += word(X0, 18, vi ? "gấp mấy lần giá trị ở 0 °C" : "times the value at 0 °C", "", "start");
      for (k = -3; k <= 3; k += 1) {
        d = py(Math.pow(2, k));
        out += line(X0, d, X0 + WIDE, d, "#D9DDE1", 1) + word(X0 - 8, d + 5, k < 0 ? "1/" + Math.pow(2, -k) : Math.pow(2, k), "", "end");
      }
      for (k = 0; k <= 100; k += 20) out += line(px(k), Y0, px(k), Y0 + 5, "#8A9299", 1) + word(px(k), Y0 + 22, k);
      out += line(X0, Y0, X0 + WIDE, Y0, "#8A9299", 1.2) + word(X0 + WIDE + 22, Y0 + 22, "°C", "", "start") + line(px(v.t), 30, px(v.t), Y0, "#8A9299", 1.2);
      [NUMBER, UNIT, WHOLE].forEach(function (colour, j) {
        d = "";
        for (i = 0; i <= 10; i += 1) d += (i ? "L" : "M") + px(10 * i) + " " + py(row(10 * i)[j] / zero[j]).toFixed(1);
        r = now[j] / zero[j];
        out += '<path d="' + d + '" style="fill:none;stroke:' + colour + ';stroke-width:2"/><circle cx="' + px(v.t) + '" cy="' + py(r).toFixed(1) + '" r="5.5" style="fill:' + colour + ';stroke:#fff"/>';
        out += word(X0 + WIDE + 10, py(row(100)[j] / zero[j]) + 5, ["D", vi ? "độ nhớt" : "viscosity", vi ? "độ dài" : "length"][j] + " ×" + r.toFixed(2), colour, "start");
      });
      return decimals(out, t);
    },
  };
})());
