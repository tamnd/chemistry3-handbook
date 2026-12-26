/* T2, chapter 3: the wave of the day or of the year in the ground, exp(-z) cos(2 pi turn - z) with z the depth in units of delta. */
chbFigure("cdc-day-and-year", (function () {
  var W = 440, H = 240, MID = 240, HALF = 150, TOP = 46, UNIT = 44, PERIOD = [86400, 3.156e7], A = 5e-7;

  function swing(z, turn) { return Math.exp(-z) * Math.cos(2 * Math.PI * turn - z); }
  function curve(f, t) {
    var d = [], k;
    for (k = 0; k <= 84; k++) { d.push((k ? "L" : "M") + t.f2(MID + HALF * f(k / 20)) + " " + t.f2(TOP + UNIT * k / 20)); }
    return d.join("");
  }
  function clean(x, vi) { return vi ? x.replace(".", ",") : x; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = Math.cos(2 * Math.PI * v.turn);
      if (Math.abs(top) < 1e-9) { top = 0; }
      return {
        delta: Math.sqrt(A * PERIOD[v.year] / Math.PI), top: 100 * top, deep: 100 * swing(1, v.turn),
        say: Math.abs(top) < 0.2 ? "turns" : top > 0 ? "warm" : "cold",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, when;
      out.push('<text class="lab" x="12" y="36" text-anchor="start">' + (vi ? "độ sâu" : "depth") + "</text>");
      out.push('<text class="lab" x="130" y="36" text-anchor="middle">' + (vi ? "lạnh hơn" : "colder") + "</text>");
      out.push('<text class="lab" x="350" y="36" text-anchor="middle">' + (vi ? "ấm hơn" : "warmer") + "</text>");
      for (k = 0; k <= 4; k++) {
        y = TOP + UNIT * k;
        out.push('<line class="' + (k ? "grid" : "axis") + '" x1="72" y1="' + y + '" x2="408" y2="' + y + '"/>');
        out.push('<text class="num" x="66" y="' + (y + 4) + '" text-anchor="end">' + (v.year ? clean((k * 2.2).toFixed(k ? 1 : 0), vi) + " m" : 12 * k + " cm") + "</text>");
      }
      out.push('<line class="axis" x1="' + MID + '" y1="' + TOP + '" x2="' + MID + '" y2="' + (TOP + 4.2 * UNIT) + '"/>');
      out.push('<path class="ref" d="' + curve(function (z) { return Math.exp(-z); }, t) + '"/>');
      out.push('<path class="ref" d="' + curve(function (z) { return -Math.exp(-z); }, t) + '"/>');
      out.push('<path class="path" d="' + curve(function (z) { return swing(z, v.turn); }, t) + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(MID + HALF * swing(0, v.turn)) + '" cy="' + TOP + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(MID + HALF * swing(1, v.turn)) + '" cy="' + (TOP + UNIT) + '"/>');
      when = clean(String(Number(((v.year ? 12 : 24) * v.turn).toFixed(1))), vi);
      if (vi) {
        when += v.year ? " tháng sau ngày ấm nhất" : " giờ sau giờ ấm nhất";
      } else {
        when += v.year ? " months after the warmest day" : " hours after the warmest hour";
      }
      out.push('<text class="lab" x="' + MID + '" y="17" text-anchor="middle">' + when + "</text>");
      return out.join("");
    },
  };
})());
