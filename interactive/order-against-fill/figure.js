/* M2, chapter 3: a map of piles of equal balls, order to the right and the filled share upwards. The slider picks a share, and the coloured line shows which orders
   the sketch leaves open for it. Only the shares 0.64 and 0.7405 are numbers. The still picture is figs/M2/m2-03-piles.py (m2-03-order-against-fill). */
chbFigure("order-against-fill", (function () {
  var W = 440, H = 290, BEST = Math.PI / Math.sqrt(18), MESS = 0.64, LOW = 0.46;
  function x(o) { return 62 + 235 * o; }
  function y(f) { return 245 - (f - LOW) / 0.3 * 205; }
  function edge(f) { return f < 0.56 ? 0.03 + 0.2 * (f - LOW) : f < MESS ? 0.05 + 0.05 * (f - 0.56) / 0.08 : 0.1 + 0.9 * Math.pow(Math.min(1, (f - MESS) / (BEST - MESS)), 1.25); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { air: 100 * (1 - v.fill), say: v.fill < 0.55 ? "loose" : v.fill < 0.635 ? "poured" : v.fill < 0.645 ? "mess" : v.fill < 0.735 ? "trade" : "best" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', pts = [], f, n;
      function at(o, f) { return t.f2(x(o)) + "," + t.f2(y(f)); }
      for (n = 0; n <= 40; n++) { f = LOW + (BEST - LOW) * n / 40; pts.push(at(edge(f), f)); }
      out += '<polygon points="' + pts.join(" ") + " " + at(1, LOW) + '" fill="#0F6868" fill-opacity="0.16"/>';
      out += '<path d="M 62 32 V 245 H 305" fill="none" stroke="currentColor"/>';
      [0.5, 0.55, 0.6, 0.65, 0.7, 0.75].forEach(function (f) {
        out += '<line x1="57" x2="62" y1="' + t.f2(y(f)) + '" y2="' + t.f2(y(f)) + '" stroke="currentColor"/><text class="lab" text-anchor="end" x="52" y="' + t.f2(y(f) + 5) + '">' + t.num(f, 2) + "</text>";
      });
      out += '<text class="lab" x="20" y="22">' + (vi ? "phần được lấp" : "filled share") + '</text><text class="lab" text-anchor="middle" x="180" y="272">' + (vi ? "độ trật tự" : "order") + "</text>";
      out += '<line x1="' + t.f2(x(edge(v.fill))) + '" x2="' + t.f2(x(1)) + '" y1="' + t.f2(y(v.fill)) + '" y2="' + t.f2(y(v.fill)) + '" stroke="#C77700" stroke-width="4" stroke-linecap="round"/>';
      [[0.1, MESS, "#C77700"], [1, BEST, "#BE123C"]].forEach(function (p) { out += '<circle cx="' + t.f2(x(p[0])) + '" cy="' + t.f2(y(p[1])) + '" r="5.5" fill="' + p[2] + '" stroke="#1F2328"/>'; });
      if (x(1) - x(edge(v.fill)) < 12) out += '<circle cx="' + t.f2(x(1)) + '" cy="' + t.f2(y(v.fill)) + '" r="9" fill="none" stroke="#C77700" stroke-width="3"/>';   // the line is shorter than the dot
      out += '<text class="lab" x="312" y="' + t.f2(y(BEST) + 5) + '">0' + (vi ? "," : ".") + "7405</text>";
      (vi ? ["Vạch cam: các độ", "trật tự còn có thể.", "Đường viền chỉ", "là phác hoạ."] : ["Orange line: the", "orders that are", "still possible.", "The outline is", "a sketch."]).forEach(function (w, n) { out += '<text class="lab" x="312" y="' + (125 + 21 * n) + '">' + w + "</text>"; });
      return out;
    },
  };
})());
