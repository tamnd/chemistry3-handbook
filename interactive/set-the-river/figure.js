/* E2, chapter 8: the oxygen of a river below a pipe, and its lowest point; see figure.yaml. */
chbFigure("set-the-river", (function () {
  var W = 460, H = 250, X0 = 44, X1 = 444, Y0 = 206, Y1 = 30, END = 10, MOST = 15, RED = "#BE123C", GREY = "#6B7280", BROWN = "#92400E";
  var FULL = [12.77, 11.29, 10.08, 9.09, 8.26, 7.56];                                          // the saturation at 5, 10, ... 30 degrees C
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function rates(v) {
    var warm = v.warmth - 20;
    return { l: v.demand, kd: 0.3 * Math.pow(1.047, warm), kr: v.air * Math.pow(1.024, warm), full: FULL[Math.round(v.warmth / 5) - 1] };
  }
  function lack(r, t) {                                                                                             // the deficit after t days; 1 mg/L at the pipe
    if (Math.abs(r.kr - r.kd) < 1e-6) return (r.kd * r.l * t + 1) * Math.exp(-r.kd * t);
    return r.kd * r.l / (r.kr - r.kd) * (Math.exp(-r.kd * t) - Math.exp(-r.kr * t)) + Math.exp(-r.kr * t);
  }
  function worst(r) {
    if (r.kd * r.l <= r.kr) return 0;                                                                               // the air is faster from the first hour
    if (Math.abs(r.kr - r.kd) < 1e-6) return (1 - 1 / r.l) / r.kd;
    return Math.log(r.kr / r.kd * (1 - (r.kr - r.kd) / (r.kd * r.l))) / (r.kr - r.kd);
  }
  function px(t) { return X0 + (X1 - X0) * t / END; }
  function py(o) { return Y0 - (Y0 - Y1) * o / MOST; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = rates(v), day = worst(r), o = r.full - lack(r, day);
      return { day: day, oxygen: Math.max(o, 0), left: r.l * Math.exp(-r.kd * day), full: r.full, say: o <= 0 ? "gone" : day === 0 ? "pipe" : o < 5 ? "low" : "enough" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', r = rates(v), d = "", k;
      for (k = 0; k <= MOST; k += 5) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 6, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= END; k += 2) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0));
      out += line("", X0, py(m.full), X1, py(m.full), ' stroke-dasharray="5 4" stroke-width="1.2" ' + ink("stroke", GREY)) + text("num", X1, py(m.full) - 6, vi ? "bão hoà" : "saturation", "end");
      for (k = 0; k <= 200; k += 1) d += (k ? "L" : "M") + t.f2(px(k / 20)) + " " + t.f2(py(Math.max(m.full - lack(r, k / 20), 0)));
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", RED) + ' d="' + d + '"/>';
      out += line("", px(m.day), Y0, px(m.day), py(m.oxygen), ' stroke-width="1" ' + ink("stroke", BROWN)) + '<circle r="5" ' + ink("fill", RED) + ' cx="' + t.f2(px(m.day)) + '" cy="' + t.f2(py(m.oxygen)) + '"/>';
      return out + text("num", X0, 18, vi ? "oxygen, mg/L" : "oxygen, mg/L", "start") + text("num", X1, 242, vi ? "số ngày sau đường ống" : "days after the pipe", "end");
    },
  };
})());
