/* O3, chapter 12: three constants and their curve over the pH; see figure.yaml. */
chbFigure("ph-curve-builder", (function () {
  var W = 440, H = 250, TOP = 3, LOW = -10, WATER = "#0F6868", ACID = "#1D4ED8", BASE = "#6B4E8A";
  function X(p) { return 44 + 26 * p; }
  function Y(e) { return 20 + 184 * (TOP - e) / (TOP - LOW); }
  function sum(v, p) { return Math.log10(Math.pow(10, v.water) + Math.pow(10, v.acid - p) + Math.pow(10, v.base - 14 + p)); }

  // which roads are the fastest somewhere between pH 0 and 14
  function leads(v) {
    var on = { water: false, acid: false, base: false };
    for (var i = 0; i <= 280; i++) {
      var p = i / 20, r = { water: v.water, acid: v.acid - p, base: v.base - 14 + p }, best = Math.max(r.water, r.acid, r.base);
      Object.keys(on).forEach(function (k) { if (r[k] >= best - 1e-9 && r[k] > -Infinity) on[k] = true; });
    }
    return on;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = Math.min(14, Math.max(0, (14 + v.acid - v.base) / 2)), on = leads(v);
      return { slowest: p, least: sum(v, p), say: on.water && on.acid && on.base ? "three" : on.acid && on.base ? "vee" : on.water && on.acid ? "left" : on.water && on.base ? "right" : "one" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, run = [];
      function text(cls, x, y, s, anchor, colour) {
        out.push('<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>");
      }
      function road(e0, slope, colour) {                       // a straight road, cut at the lower edge
        var a = 0, b = 14;
        if (slope < 0) b = Math.min(14, e0 - LOW);
        if (slope > 0) a = Math.max(0, LOW - e0);
        if (b <= a || (!slope && e0 < LOW)) return;
        out.push('<path d="M' + t.f2(X(a)) + " " + t.f2(Y(e0 + slope * a)) + "L" + t.f2(X(b)) + " " + t.f2(Y(e0 + slope * b)) + '" stroke="' + colour + '" stroke-width="1.4" stroke-dasharray="5 3" fill="none"/>');
      }
      for (i = 0; i <= 7; i++) out.push('<path class="grid" d="M' + X(2 * i) + " " + Y(TOP) + "V" + Y(LOW) + '"/>');
      for (i = LOW; i <= TOP - 1; i += 2) out.push('<path class="grid" d="M' + X(0) + " " + t.f2(Y(i)) + "H" + X(14) + '"/>');
      road(v.water, 0, WATER);
      road(v.acid, -1, ACID);
      road(v.base - 14, 1, BASE);
      for (i = 0; i <= 280; i++) {
        var e = sum(v, i / 20);
        if (e >= LOW) run.push(t.f2(X(i / 20)) + " " + t.f2(Y(e)));
        if ((e < LOW || i === 280) && run.length) {
          if (run.length > 1) out.push('<path class="line" style="stroke-width:2.4" d="M' + run.join("L") + '"/>');
          run = [];
        }
      }
      if (m.least >= LOW) out.push('<circle cx="' + t.f2(X(m.slowest)) + '" cy="' + t.f2(Y(m.least)) + '" r="4.5" fill="#fff" stroke="#B45309" stroke-width="2"/>');
      out.push('<path class="axis" d="M' + X(0) + " " + Y(TOP) + "V" + Y(LOW) + "H" + X(14) + '"/>');
      for (i = 0; i <= 7; i++) text("num", X(2 * i), Y(LOW) + 13, String(2 * i), "middle");
      for (i = LOW; i <= TOP - 1; i += 2) text("num", X(0) - 5, Y(i) + 3.5, (i < 0 ? "\u2212" : "") + Math.abs(i), "end");
      text("num", X(7), Y(LOW) + 29, "pH", "middle");
      text("num", 6, 12, vi ? "lg k, k theo 1/s" : "lg k, k in 1/s", "start");
      text("num", 130, 12, vi ? "nước" : "water", "start", WATER);
      text("num", 190, 12, "H⁺", "start", ACID);
      text("num", 230, 12, "OH⁻", "start", BASE);
      text("num", 280, 12, vi ? "đậm: tổng" : "thick: the sum", "start");
      text("num", W - 6, Y(LOW) + 29, vi ? "mô hình" : "model", "end");
      return out.join("");
    },
  };
})());
