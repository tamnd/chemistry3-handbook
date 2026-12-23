/* E1, chapter 7: the gas against the cream of tartar for the chosen baking soda. The line bends where both are used up; the two bars at the right are what is left over.
   Molar masses 84.007 and 188.177 g/mol, one mole of gas 24.4654 L at 25 degrees Celsius and 1 atm. See figure.yaml. */
chbFigure("gas-chooser", (function () {
  var W = 400, H = 225, X0 = 40, X1 = 256, Y0 = 178, Y1 = 30, TEAL = "#0F6868", INK = "#5A6470", BLUE = "#1D4ED8", RED = "#BE123C";
  var SODA = 84.007, TARTAR = 188.177, MOLAR = 24.46540369658722;
  var WORDS = { en: ["cream of tartar, g", "gas, L", "left over, g", "baking soda", "acid"], vi: ["cream of tartar, g", "khí, L", "còn thừa, g", "baking soda", "axit"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function gas(soda, acid) { return MOLAR * Math.min(soda / SODA, acid / TARTAR); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var used = Math.min(v.soda / SODA, v.acid / TARTAR), a = v.soda - used * SODA, b = v.acid - used * TARTAR;
      return { gas: used * MOLAR, sodaleft: a, acidleft: b, say: a > 0.05 ? "little" : b > 0.115 ? "much" : "right" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], bend = v.soda / SODA * TARTAR, k;
      function x(acid) { return X0 + (X1 - X0) * acid / 25; }
      function y(litres) { return Y0 - (Y0 - Y1) * litres / 3; }
      function bar(at, mass, hex, word) {
        var top = Y0 - (Y0 - Y1) * mass / 25;
        out.push('<rect x="' + at + '" y="' + top + '" width="26" height="' + (Y0 - top) + '" stroke-width="1.2" style="' + ink("fill", hex, 40) + ";" + ink("stroke", hex) + '"/>');
        out.push('<text class="lab" x="' + (at + 13) + '" y="' + (top - 5) + '" text-anchor="middle">' + t.num(mass, 1) + "</text>");
        out.push('<text class="lab" x="' + (at + 13) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + word + "</text>");
      }
      for (k = 0; k <= 3; k++) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(k) + '" y2="' + y(k) + '" stroke-width="' + (k ? 0.6 : 1.6) + '" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="' + (X0 - 7) + '" y="' + (y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (k = 0; k <= 25; k += 5) out.push('<text class="lab" x="' + x(k) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>");
      out.push('<path d="M' + x(0) + " " + y(0) + "L" + x(Math.min(bend, 25)) + " " + y(gas(v.soda, Math.min(bend, 25))) + "L" + x(25) + " " + y(gas(v.soda, 25)) + '" fill="none" stroke-width="2.6" style="' + ink("stroke", TEAL) + '"/>');
      out.push('<line x1="' + x(v.acid) + '" x2="' + x(v.acid) + '" y1="' + Y0 + '" y2="' + y(m.gas) + '" stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", INK) + '"/>');
      out.push('<circle cx="' + x(v.acid) + '" cy="' + y(m.gas) + '" r="6" stroke-width="2" style="' + ink("fill", TEAL, 35) + ";" + ink("stroke", TEAL) + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="17">' + words[1] + "</text>");
      out.push('<text class="lab" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + words[0] + "</text>");
      out.push('<line x1="280" x2="394" y1="' + Y0 + '" y2="' + Y0 + '" stroke-width="1.6" style="' + ink("stroke", INK) + '"/>');
      out.push('<text class="lab" x="337" y="' + (Y0 + 36) + '" text-anchor="middle">' + words[2] + "</text>");
      bar(293, m.sodaleft, BLUE, words[3]);
      bar(355, m.acidleft, RED, words[4]);
      return out.join("");
    },
  };
})());
