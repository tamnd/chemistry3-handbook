/* P6, chapter 7: ethane seen along its middle bond. The reader turns the front end and chooses the temperature; see figure.yaml. The
   levels of the turn were found by figs/P6/p6-07-loose-parts.py and stand here in 1/cm above the lowest one. */
chbFigure("loose-parts", (function () {
  var W = 440, H = 270, CM = 1.438776877, HUMP = 12.25, F = 10.07868, STEP = 289, LEVELS = [
    0, 0, 0, 279.9, 279.9, 280, 529.2, 531.9, 531.9, 736.3, 736.3, 760.4, 871.7, 936,
    936, 1068.3, 1068.3, 1222.5, 1227.5, 1407.5, 1407.5, 1612.9, 1612.9, 1840, 1840.1, 2088.5, 2088.5, 2357.8,
    2357.8, 2647.9, 2647.9, 2958.5, 2958.5, 3289.6, 3289.6, 3641.1, 3641.1, 4013, 4013, 4405.2, 4405.2, 4817.6,
    4817.6, 5250.4, 5250.4, 5703.3, 5703.3, 6176.5, 6176.5, 6669.9, 6669.9, 7183.5, 7183.5, 7717.4, 7717.4];
  var WAY = "#1D4ED8", MANY = "#B45309", ENERGY = "#BE123C", STORE = "#57606B", GREY = "#6B7280", X = 104, Y = 92;
  function levels(T) { return LEVELS.reduce(function (s, e) { return s + Math.exp(-e * CM / T); }, 0) / 3; }
  function spring(T) { return 1 / (1 - Math.exp(-STEP * CM / T)); }
  function free(T) { return Math.sqrt(Math.PI * T / (F * CM)) / 3; }
  function high(a) { return HUMP / 2 * (1 - Math.cos(3 * a * Math.PI / 180)); }
  function text(c, x, y, s, anchor, color) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + color + '"' : "") + ">" + s + "</text>";
  }
  function end(angle, front) {
    var out = "", k, a, u, v, color = front ? WAY : STORE, r0 = front ? 0 : 26;
    for (k = 0; k < 3; k++) {
      a = (angle + 120 * k) * Math.PI / 180;
      u = Math.sin(a);
      v = -Math.cos(a);
      out += '<line x1="' + (X + r0 * u).toFixed(1) + '" y1="' + (Y + r0 * v).toFixed(1) + '" x2="' + (X + 56 * u).toFixed(1) + '" y2="' + (Y + 56 * v).toFixed(1) + '" stroke="' + color + '" stroke-width="3"/>';
      out += '<circle cx="' + (X + 64 * u).toFixed(1) + '" cy="' + (Y + 64 * v).toFixed(1) + '" r="' + (front ? 9 : 12) + '" fill="' + (front ? "#E8EDFC" : "#A9AEB4") + '" stroke="' + color + '" stroke-width="1.4"/>';
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn" },
    model: function (v) {
      var e = high(v.turn);
      return { place: e, levels: levels(v.T), spring: spring(v.T), free: free(v.T), say: e > 0.9 * HUMP ? "hump" : e < 0.1 * HUMP ? "well" : "slope" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, p, d;
      function at(T, q) { return [242 + 0.176 * T, 226 - 38 * q]; }
      function low(a) { return [24 + 160 * a / 360, 240 - 3.6 * high(a)]; }
      function curve(f, color, dash) {
        d = "";
        for (i = 20; i <= 1000; i += 20) { p = at(i, f(i)); d += (d ? "L" : "M") + t.f2(p[0]) + " " + t.f2(p[1]); }
        out.push('<path d="' + d + '" fill="none" stroke="' + color + '" stroke-width="1.9"' + (dash ? ' stroke-dasharray="5 3"' : "") + "/>");
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(end(60, false), '<circle cx="' + X + '" cy="' + Y + '" r="26" fill="#fff" stroke="' + STORE + '" stroke-width="1.6"/>', end(v.turn, true));
      d = "";
      for (i = 0; i <= 360; i += 5) { p = low(i); d += (d ? "L" : "M") + t.f2(p[0]) + " " + t.f2(p[1]); }
      out.push('<path d="' + d + '" fill="none" stroke="' + ENERGY + '" stroke-width="1.6"/>');
      p = low(v.turn);
      out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="4.5" fill="' + ENERGY + '"/>');
      out.push(text("num", 104, 260, vi ? "năng lượng của chỗ này" : "energy of the place", "middle", ENERGY));
      out.push('<line class="axis" x1="242" y1="226" x2="424" y2="226"/><line class="axis" x1="242" y1="226" x2="242" y2="30"/>');
      for (i = 0; i <= 5; i++) out.push(text("num", 236, at(0, i)[1] + 4, String(i), "end"));
      [0, 500, 1000].forEach(function (T) { out.push(text("num", at(T, 0)[0], 241, String(T))); });
      out.push(text("num", 330, 258, "T / K"));
      out.push(text("lab", 240, 20, vi ? "tổng của phép quay" : "sum of the turn", "start"));
      curve(free, GREY, true);
      curve(spring, ENERGY, true);
      curve(levels, MANY, false);
      out.push(text("num", 340, 58, vi ? "quay tự do" : "free turn", "end", GREY));
      out.push(text("num", 384, 154, vi ? "lò xo" : "spring", "start", ENERGY));
      out.push(text("num", 366, 122, vi ? "các mức" : "levels", "end", MANY));
      p = at(v.T, m.levels);
      out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="4.5" fill="#fff" stroke="' + MANY + '" stroke-width="2"/>');
      return out.join("");
    }
  };
})());
