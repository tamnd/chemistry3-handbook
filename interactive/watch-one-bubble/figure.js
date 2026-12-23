/* E1, chapter 7: one bubble in a glass. The thin rings are its places after whole steps of time, so the reader sees the distances grow. The bars at the right have its width
   and its gas. The radius grows evenly, 0.05 + 0.085 k, and the speed as the square of the radius. See figure.yaml. */
chbFigure("watch-one-bubble", (function () {
  var W = 400, H = 240, TOP = 30, FOOT = 220, X = 110, WATER = "#0284C7", INK = "#5A6470", TEAL = "#0F6868";
  var WORDS = { en: ["width", "gas"], vi: ["bề rộng", "lượng khí"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function radius(k) { return 0.05 + 0.085 * k; }
  function cube(k) { return Math.pow(radius(k), 3); }
  function way(k) { return (cube(k) - cube(0)) / (cube(4) - cube(0)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = radius(v.step) / radius(4);
      return { width: 100 * w, gas: 100 * w * w * w, way: 100 * way(v.step), say: v.step < 1.5 ? "small" : v.step < 3 ? "middle" : "fast" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function y(step) { return FOOT - 5 - 158 * way(step); }
      function ring(step, main) {
        out.push('<circle cx="' + X + '" cy="' + y(step) + '" r="' + 42 * radius(step) + '" stroke-width="' + (main ? 2 : 0.9) + '" ' + (main ? "" : 'stroke-dasharray="3 3" fill="none" ')
          + 'style="' + (main ? ink("fill", WATER, 6) + ";" : "") + ink("stroke", main ? WATER : INK) + '"/>');
      }
      function bar(at, part, word) {
        var top = 190 - 140 * part / 100;
        out.push('<rect x="' + at + '" y="50" width="40" height="140" fill="none" stroke-width="0.8" style="' + ink("stroke", INK) + '"/>');
        out.push('<rect x="' + at + '" y="' + top + '" width="40" height="' + (190 - top) + '" style="' + ink("fill", TEAL, 55) + '"/>');
        out.push('<text class="lab" x="' + (at + 20) + '" y="43" text-anchor="middle">' + Math.round(part) + "</text>");
        out.push('<text class="lab" x="' + (at + 20) + '" y="207" text-anchor="middle">' + word + "</text>");
      }
      out.push('<rect x="50" y="' + TOP + '" width="120" height="' + (FOOT - TOP) + '" style="' + ink("fill", WATER, 14) + '"/>');
      out.push('<line x1="50" x2="170" y1="' + TOP + '" y2="' + TOP + '" stroke-width="1.4" style="' + ink("stroke", WATER) + '"/>');
      out.push('<path d="M50 14V' + FOOT + "H170V14" + '" fill="none" stroke-width="2" style="' + ink("stroke", INK) + '"/>');
      for (k = 0; k < v.step; k++) ring(k, false);
      ring(v.step, true);
      bar(230, m.width, words[0]);
      bar(310, m.gas, words[1]);
      return out.join("");
    },
  };
})());
