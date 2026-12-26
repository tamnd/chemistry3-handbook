/* P5, chapter 13: a turning ring of gas and its line of carbon monoxide at 115,271 MHz, for a speed and a tilt that the reader chooses. Each piece of the ring gives a small hill 12 km/s wide (the
   spread of its clouds), at the speed that it has along our line. Each line is drawn to the full height. The same sum as in figs/P5/p5-13-turning-galaxy.py. */
chbFigure("turning-galaxy", (function () {
  var W = 420, H = 270, CX = 100, CY = 128, R = 66, X0 = 212, X1 = 408, Y0 = 210, YT = 62, LIM = 135, WIDE = 12, NU = 115271.2018, C = 299792.458, BLUE = "#1D4ED8", RED = "#BE123C";

  function along(v) { return v.v * Math.sin(v.tilt * Math.PI / 180); }
  function X(f) { return X0 + (X1 - X0) * (f + LIM) / (2 * LIM); }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(s) {
    var out = [], top = 0, f, k, u, sum;
    for (f = -LIM; f <= LIM; f++) {
      for (sum = 0, k = 0; k < 180; k++) { u = (f / NU * C - s * Math.cos((k + 0.5) * Math.PI / 180)) / WIDE; sum += Math.exp(-0.5 * u * u); }
      out.push(sum);
      if (sum > top) top = sum;
    }
    return out.map(function (y) { return y / top; });
  }
  function arrow(x, y, d, colour) {
    if (Math.abs(d) < 7) return "";
    var e = y + d, h = d > 0 ? -6 : 6;
    return '<path fill="none" stroke="' + colour + '" stroke-width="2" d="M' + x + " " + y.toFixed(1) + "V" + e.toFixed(1) + "M" + (x - 4) + " " + (e + h).toFixed(1) + "L" + x + " " + e.toFixed(1) + "L" + (x + 4) + " " + (e + h).toFixed(1) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = along(v), h = line(s), mid = 100 * h[LIM];
      return { speed: s, shift: NU * s / C, dip: mid, say: v.v === 0 ? "still" : mid > 99.5 ? "one" : v.tilt > 80 ? "edge" : "slant" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = along(v), h = line(s), ry = R * Math.cos(v.tilt * Math.PI / 180), d = 0.17 * v.v * Math.cos(v.tilt * Math.PI / 180), k, a = "", b = "", p, moves = m.shift > 0.05;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function arc(from, colour, dash) {
        var q = "", i, w;
        for (i = 0; i <= 60; i++) { w = (from + 3 * i) * Math.PI / 180; q += (q ? "L" : "M") + t.f2(CX + R * Math.cos(w)) + " " + t.f2(CY - ry * Math.sin(w)); }
        return '<path fill="none" stroke="' + colour + '" stroke-width="4"' + (dash ? ' stroke-dasharray="7 4"' : "") + ' d="' + q + '"/>';
      }
      out.push(arc(90, moves ? BLUE : "#4B5563", false), arc(-90, moves ? RED : "#4B5563", moves));
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="4" fill="#1F2937"/>');
      out.push(arrow(CX - R - 14, CY, d, "#4B5563"), arrow(CX + R + 14, CY, -d, "#4B5563"));
      for (k = 0; k <= 2 * LIM; k++) {
        p = t.f2(X(k - LIM)) + " " + t.f2(Y0 - (Y0 - YT) * h[k]);
        if (k <= LIM) a += (a ? "L" : "M") + p;
        if (k >= LIM) b += (b ? "L" : "M") + p;
      }
      out.push('<path fill="none" stroke="' + RED + '" stroke-width="2.2" stroke-dasharray="6 3.5" d="' + a + '"/>', '<path fill="none" stroke="' + BLUE + '" stroke-width="2.2" d="' + b + '"/>');
      out.push('<path stroke="#6B7280" stroke-width="1" stroke-dasharray="1.5 3" d="M' + t.f2(X(0)) + " " + Y0 + "V" + (YT - 8) + '"/>', '<path class="axis" d="M' + X0 + " " + Y0 + "H" + X1 + '"/>');
      for (k = -100; k <= 100; k += 50) out.push('<path class="tick" d="M' + t.f2(X(k)) + " " + Y0 + 'v4"/>', text("num", X(k), Y0 + 15, String(k).replace("-", "−")));
      out.push(text("lab", X1, Y0 + 32, vi ? "độ dịch, MHz" : "shift, MHz", "end"), text("lab", 10, 20, vi ? "vòng khí" : "the ring", "start"), text("lab", X0, 20, vi ? "vạch của nó" : "its line", "start"));
      if (moves) out.push(text("lab", 10, 236, vi ? "nét liền: đi tới" : "solid: comes", "start", ' style="fill:' + BLUE + '"'), text("lab", 10, 254, vi ? "nét đứt: đi xa" : "dashed: goes", "start", ' style="fill:' + RED + '"'));
      return out.join("");
    },
  };
})());
