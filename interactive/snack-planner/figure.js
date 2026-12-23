/* E1, chapter 3: sweets at a chosen distance in time. The curve of one sweet goes through three measured means (7.0, 5.1 after 7 minutes, 5.5 after 12);
   the falls do not add, the deepest one counts. See figure.yaml. */
chbFigure("snack-planner", (function () {
  var W = 440, H = 225, X0 = 40, X1 = 424, Y0 = 180, Y1 = 34, END = 300, RED = "#BE123C", INK = "#5A6470";
  var BELOW = 12 - 7 * (1 - Math.sqrt(1 - 1.5 / 1.9));
  var WORDS = { en: ["hours after the first sweet", "pH in the film"], vi: ["số giờ sau viên kẹo đầu tiên", "pH trong mảng bám"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function dip(t) {
    if (t <= 0) return 0;
    if (t < 7) return 1.9 * (1 - (1 - t / 7) * (1 - t / 7));
    return 1.9 / (1 + Math.pow((t - 7) / 12.07, 1.5));
  }
  function ph(t, v) {
    var most = 0, k;
    for (k = 0; k < v.n; k++) most = Math.max(most, dip(t - k * v.gap));
    return 7 - most;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var apart = v.n > 1 && v.gap >= BELOW;
      return { minutes: apart ? v.n * BELOW : (v.n - 1) * v.gap + BELOW, falls: v.n > 1 && v.gap > 0 ? v.n : 1,
        say: v.n === 1 || v.gap === 0 ? "one" : apart ? "apart" : "joined" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "", k;
      function x(min) { return X0 + (X1 - X0) * min / END; }
      function y(p) { return Y0 - (Y0 - Y1) * (p - 4.8) / 2.4; }
      out.push('<rect x="' + X0 + '" y="' + y(5.5) + '" width="' + (X1 - X0) + '" height="' + (Y0 - y(5.5)) + '" style="' + ink("fill", INK, 20) + '"/>');
      [5.5, 7].forEach(function (p) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(p) + '" y2="' + y(p) + '" stroke-width="0.6" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="' + (X0 - 6) + '" y="' + (y(p) + 4) + '" text-anchor="end">' + (p === 7 ? "7" : t.lang === "vi" ? "5,5" : "5.5") + "</text>");
      });
      out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>');
      for (k = 0; k <= 5; k++) out.push('<text class="lab" x="' + x(60 * k) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>");
      for (k = 0; k <= 2 * END; k++) d += (k ? "L" : "M") + x(k / 2).toFixed(1) + " " + y(ph(k / 2, v)).toFixed(1);
      out.push('<path d="' + d + '" fill="none" stroke-width="2.2" style="' + ink("stroke", RED) + '"/>');
      for (k = 0; k < v.n; k++) out.push('<rect x="' + (x(k * v.gap) - 3) + '" y="' + (Y1 - 12) + '" width="6" height="6" style="' + ink("fill", "#B45309") + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="15">' + words[1] + "</text>");
      out.push('<text class="lab" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + words[0] + "</text>");
      return out.join("");
    },
  };
})());
