/* A3, chapter 10: three ions with one charge run one metre after one push. See figure.yaml. */
chbFigure("race-of-ions", (function () {

  var W = 460, H = 310, X0 = 60, LONG = 370, INK = "#334155", END = 11;
  var U_KG = 1.66053906660e-27, E = 1.602176634e-19;       // kg, C
  var IONS = [[69.0447, "69", "#B45309", 6], [138.0662, "138", "#0F766E", 8], [195.0877, "195", "#1D4ED8", 10]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function flight(mz, volt) { return 1e6 * Math.sqrt(mz * U_KG / (2 * E * volt)); }       // µs for one metre
  function T(t) { return X0 + LONG * t / END; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var times = IONS.map(function (ion) { return flight(ion[0], 1000 * v.volt); });
      var there = times.filter(function (t) { return t <= v.time; }).length;
      return { times: times, first: times[0], last: times[2], way: 100 * Math.min(1, v.time / times[2]), say: ["none", "one", "two", "all"][there] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, floor = 262, path = "";
      IONS.forEach(function (ion, i) {
        var y = 36 + 32 * i, x = X0 + LONG * Math.min(1, v.time / m.times[i]);
        out.push('<path stroke-width="1" stroke-opacity="0.6" ' + ink("stroke", "#94A3B8") + ' d="M' + X0 + " " + y + "H" + (X0 + LONG) + '"/>');
        out.push(text("num", X0 - 16, y + 4, ion[1], "end"), '<circle ' + ink("fill", ion[2]) + ' cx="' + x.toFixed(1) + '" cy="' + y + '" r="' + ion[3] + '"/>');
        out.push('<path stroke="#fff" stroke-width="1.6" d="M' + (x - 3.5).toFixed(1) + " " + y + "h7m-3.5 -3.5v7" + '"/>');
      });
      out.push('<path stroke-width="4" ' + ink("stroke", "#0F6868") + ' d="M' + (X0 + LONG + 12) + ' 20V116"/>');
      out.push(text("lab", X0, 138, vi ? "cú đẩy" : "push", "start"), text("lab", X0 + LONG / 2, 138, vi ? "một mét" : "one metre"), text("lab", X0 + LONG + 14, 138, vi ? "đầu dò" : "detector", "end"));
      for (k = 0; k <= 550; k++) {
        var u = END * k / 550, s = 0;
        if (u > v.time) break;
        IONS.forEach(function (ion, i) { s += Math.exp(-Math.pow((u - m.times[i]) / 0.05, 2)); });
        path += (k ? "L" : "M") + T(u).toFixed(1) + " " + (floor - 84 * Math.min(1, s)).toFixed(1);
      }
      out.push('<path fill="none" stroke-width="1" ' + ink("stroke", INK) + ' d="M' + X0 + " 168V" + floor + "H" + (X0 + LONG) + '"/>');
      out.push('<path fill="none" stroke-width="2" stroke-linejoin="round" ' + ink("stroke", "#1D4ED8") + ' d="' + path + '"/>');
      out.push('<path stroke-width="1" stroke-dasharray="3 3" ' + ink("stroke", INK) + ' d="M' + T(v.time).toFixed(1) + " 172V" + floor + '"/>');
      for (k = 0; k <= END; k++) out.push(text("num", T(k), floor + 16, String(k)));
      out.push(text("lab", X0 + LONG / 2, floor + 36, vi ? "thời gian, µs" : "time, µs"), text("lab", X0 - 8, 180, vi ? "tín hiệu" : "signal", "end"), text("lab", X0 + LONG, floor + 36, vi ? "mô hình" : "model", "end"));
      return out.join("");
    },
  };
})());
