/* E1, chapter 7: the rise of the model dough against the time at the chosen temperature, and the jar at the chosen hour. The grey line is the same dough at 20 degrees.
   The speed has three cardinal temperatures, as in figs/E1/_e1_07.py. See figure.yaml. */
chbFigure("warm-the-dough", (function () {
  var W = 400, H = 225, X0 = 40, X1 = 280, Y0 = 178, Y1 = 32, CRUST = "#8A4B12", INK = "#5A6470", COLD = 2.8, BEST = 40, END = 52;
  var WORDS = { en: ["time, hours", "rise, cm", "20 °C", "start"], vi: ["thời gian, giờ", "độ nở, cm", "20 °C", "lúc đầu"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function speed(t) {
    var a = BEST - COLD, b = BEST - END;
    return t <= COLD || t >= END ? 0 : (t - END) * (t - COLD) * (t - COLD) / (a * (a * (t - BEST) - b * (BEST + COLD - 2 * t)));
  }
  function rise(hours, t) { return 9 * (1 - Math.exp(Math.log(5 / 9) * Math.pow(hours * speed(t) / speed(30), 1.15))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { rise: rise(v.hours, v.temp), ready: speed(30) / speed(v.temp), say: v.temp < 14 ? "cold" : v.temp > 44 ? "hot" : v.temp >= 36 ? "best" : "good" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, top, foot = Y0 - 26;
      function x(h) { return X0 + (X1 - X0) * h / 12; }
      function y(cm) { return Y0 - (Y0 - Y1) * cm / 9; }
      function line(temp) {
        var d = "", i;
        for (i = 0; i <= 120; i++) d += (i ? "L" : "M") + x(i / 10).toFixed(1) + " " + y(rise(i / 10, temp)).toFixed(1);
        return d;
      }
      for (k = 0; k <= 8; k += 2) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(k) + '" y2="' + y(k) + '" stroke-width="' + (k ? 0.6 : 1.6) + '" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="' + (X0 - 7) + '" y="' + (y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (k = 0; k <= 12; k += 2) out.push('<text class="lab" x="' + x(k) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>");
      out.push('<path d="' + line(20) + '" fill="none" stroke-width="1.4" stroke-dasharray="5 4" style="' + ink("stroke", INK) + '"/>');
      out.push('<path d="' + line(v.temp) + '" fill="none" stroke-width="2.6" style="' + ink("stroke", CRUST) + '"/>');
      out.push('<circle cx="' + x(v.hours) + '" cy="' + y(m.rise) + '" r="6" stroke-width="2" style="' + ink("fill", CRUST, 35) + ";" + ink("stroke", CRUST) + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="17">' + words[1] + "</text>");
      out.push('<text class="lab" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + words[0] + "</text>");
      out.push('<line x1="196" x2="220" y1="12" y2="12" stroke-width="1.4" stroke-dasharray="5 4" style="' + ink("stroke", INK) + '"/>');
      out.push('<text class="lab" x="226" y="16">' + words[2] + "</text>");
      top = foot - (foot - 40) * m.rise / 9;
      out.push('<path d="M316 ' + Y0 + "V" + top + "Q343 " + (top - 10) + " 370 " + top + "V" + Y0 + 'Z" stroke-width="1" style="' + ink("fill", CRUST, 35) + ";" + ink("stroke", CRUST) + '"/>');
      out.push('<path d="M316 22V' + Y0 + "H370V22" + '" fill="none" stroke-width="2" style="' + ink("stroke", INK) + '"/>');
      out.push('<line x1="306" x2="380" y1="' + foot + '" y2="' + foot + '" stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", INK) + '"/>');
      out.push('<text class="lab" x="343" y="' + (foot + 17) + '" text-anchor="middle">' + words[3] + "</text>");
      return out.join("");
    },
  };
})());
