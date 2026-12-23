/* E1, chapter 8: one model enzyme. The curve has the cuts up to the chosen time at every temperature, with its own highest point set to 100;
   the ring stands at the chosen temperature, and the bar at the right is the part of the enzyme that still has its shape. See figure.yaml. */
chbFigure("warm-and-wait", (function () {
  var W = 400, H = 225, X0 = 46, X1 = 306, Y0 = 178, Y1 = 32, TEAL = "#0F6868", INK = "#5A6470";
  var WORDS = { en: ["temperature, °C", "cuts, highest point = 100", "whole"], vi: ["nhiệt độ, °C", "số nhát cắt, cao nhất = 100", "còn nguyên"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function lost(temp) { return 0.002 * Math.exp((temp - 40) / 3.5); }
  function cuts(temp, minutes) { return Math.pow(2, temp / 10) * (1 - Math.exp(-lost(temp) * minutes)) / lost(temp); }
  function best(minutes) {
    var top = [0, 0], k, c;
    for (k = 0; k <= 650; k++) { c = cuts(10 + 0.1 * k, minutes); if (c > top[0]) top = [c, 10 + 0.1 * k]; }
    return top;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = best(v.minutes), part = 100 * cuts(v.temp, v.minutes) / top[0];
      return { cuts: part, left: 100 * Math.exp(-lost(v.temp) * v.minutes), say: part >= 90 ? "best" : v.temp < top[1] ? "slow" : "spoiled" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], top = best(v.minutes)[0], d = "", k;
      function x(temp) { return X0 + (X1 - X0) * (temp - 10) / 65; }
      function y(part) { return Y0 - (Y0 - Y1) * part / 100; }
      [0, 50, 100].forEach(function (p) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(p) + '" y2="' + y(p) + '" stroke-width="' + (p ? 0.6 : 1.6) + '" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="' + (X0 - 6) + '" y="' + (y(p) + 4) + '" text-anchor="end">' + p + "</text>");
      });
      for (k = 10; k <= 70; k += 10) out.push('<text class="lab" x="' + x(k) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>");
      for (k = 0; k <= 130; k++) d += (k ? "L" : "M") + x(10 + k / 2).toFixed(1) + " " + y(100 * cuts(10 + k / 2, v.minutes) / top).toFixed(1);
      out.push('<path d="' + d + '" fill="none" stroke-width="2.4" style="' + ink("stroke", TEAL) + '"/>');
      out.push('<line x1="' + x(v.temp) + '" x2="' + x(v.temp) + '" y1="' + Y0 + '" y2="' + y(m.cuts) + '" stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", INK) + '"/>');
      out.push('<circle cx="' + x(v.temp) + '" cy="' + y(m.cuts) + '" r="6" stroke-width="2" style="' + ink("fill", TEAL, 35) + ";" + ink("stroke", TEAL) + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="18">' + words[1] + "</text>");
      out.push('<text class="lab" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + words[0] + "</text>");
      out.push('<rect x="336" y="' + Y1 + '" width="30" height="' + (Y0 - Y1) + '" fill="none" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>');
      out.push('<rect x="336" y="' + y(m.left) + '" width="30" height="' + (Y0 - y(m.left)) + '" style="' + ink("fill", TEAL, 55) + '"/>');
      out.push('<text class="lab" x="351" y="' + (Y1 - 8) + '" text-anchor="middle">' + Math.round(m.left) + " %</text>");
      out.push('<text class="lab" x="351" y="' + (Y0 + 16) + '" text-anchor="middle">' + words[2] + "</text>");
      return out.join("");
    },
  };
})());
