/* E1, chapter 6: a drop as a piece of a ball, from its width and its height. The line at the right edge touches the drop, and the arc through
   the water is the contact angle. Below the drop lies its measure in millimetres. See figure.yaml. */
chbFigure("drop-meter", (function () {
  var W = 400, H = 230, FLOOR = 172, MID = 200, MM = 54, BLUE = "#0284C7", LINE = "#86198F", STEEL = "#5B6470";
  var WORDS = { en: ["width", "height"], vi: ["bề rộng", "chiều cao"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  function at(x) { return Math.round(100 * x) / 100; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var angle = 2 * Math.atan(2 * v.height / v.width) * 180 / Math.PI, half = v.width / 2;
      var volume = Math.PI * v.height * (3 * half * half + v.height * v.height) / 6;
      return { angle: angle, volume: volume, say: volume > 10 ? "heavy" : Math.abs(angle - 90) < 0.01 ? "half" : angle > 90 ? "tall" : angle > 60 ? "middle" : "flat" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [];
      var half = MM * v.width / 2, h = MM * v.height, r = (half * half + h * h) / (2 * h), th = m.angle * Math.PI / 180, right = MID + half;
      out.push('<rect x="14" y="' + FLOOR + '" width="372" height="13" style="' + ink("fill", STEEL, 45) + '"/>');
      for (k = 0; k <= 60; k++) {
        var a = -th + 2 * th * k / 60;
        pts.push((k ? "L" : "M") + at(MID + r * Math.sin(a)) + " " + at(FLOOR - h + r - r * Math.cos(a)));
      }
      out.push('<path d="' + pts.join(" ") + ' Z" stroke-width="2" style="' + ink("fill", BLUE, 24) + ";" + ink("stroke", BLUE) + '"/>');
      out.push('<line x1="14" x2="386" y1="' + FLOOR + '" y2="' + FLOOR + '" stroke-width="1.6" style="' + ink("stroke", STEEL) + '"/>');
      /* The tangent leaves the right edge at the angle theta, counted from the floor through the water. */
      out.push('<line x1="' + at(right) + '" y1="' + FLOOR + '" x2="' + at(right - 74 * Math.cos(th)) + '" y2="' + at(FLOOR - 74 * Math.sin(th)) + '" stroke-width="2.4" style="' + ink("stroke", LINE) + '"/>');
      pts = [];
      for (k = 0; k <= 30; k++) pts.push((k ? "L" : "M") + at(right - 24 * Math.cos(th * k / 30)) + " " + at(FLOOR - 24 * Math.sin(th * k / 30)));
      out.push('<path d="' + pts.join(" ") + '" fill="none" stroke-width="2.4" style="' + ink("stroke", LINE) + '"/>');
      out.push('<text class="lab" x="' + at(Math.min(372, right + 22)) + '" y="' + (FLOOR - 8) + '" text-anchor="middle">' + Math.round(m.angle) + "°</text>");
      out.push('<line x1="' + at(MID - half) + '" x2="' + at(right) + '" y1="196" y2="196" stroke-width="1.6" style="' + ink("stroke", STEEL) + '"/>');
      [MID - half, right].forEach(function (x) { out.push('<line x1="' + at(x) + '" x2="' + at(x) + '" y1="191" y2="201" stroke-width="1.6" style="' + ink("stroke", STEEL) + '"/>'); });
      out.push('<text class="lab" x="' + MID + '" y="216" text-anchor="middle">' + words[0] + " " + v.width.toFixed(2) + " mm</text>");
      out.push('<line x1="28" x2="28" y1="' + FLOOR + '" y2="' + at(FLOOR - h) + '" stroke-width="1.6" style="' + ink("stroke", STEEL) + '"/>');
      [FLOOR, FLOOR - h].forEach(function (y) { out.push('<line x1="23" x2="33" y1="' + at(y) + '" y2="' + at(y) + '" stroke-width="1.6" style="' + ink("stroke", STEEL) + '"/>'); });
      out.push('<text class="lab" x="16" y="' + at(Math.max(22, FLOOR - h - 10)) + '">' + words[1] + " " + v.height.toFixed(2) + " mm</text>");
      return decimals(out.join(""), t);
    },
  };
})());
