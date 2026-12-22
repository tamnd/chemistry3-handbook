/* F1, chapter 1: two factors equal to one, each of which can be turned over, and the units that are left. */
chbFigure("turn-the-factors", (function () {
  var W = 460, H = 230, NUMBER = "#2F6690", UNIT = "#B3471B", WHOLE = "#0F6868", NA = 6.02214076e23;
  var UP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
  function ten(n) { return "10" + String(n).split("").map(function (d) { return UP[d]; }).join(""); }
  function word(x, y, s, colour, size) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle" style="' + (colour ? "fill:" + colour + ";" : "") +
      "font-size:" + (size || 15) + 'px">' + s + "</text>";
  }
  function fraction(x, y, half, top, low) {
    return word(x, y - 9, top, UNIT) + '<line class="axis" x1="' + (x - half) + '" y1="' + y + '" x2="' + (x + half) + '" y2="' + y + '"/>' + word(x, y + 20, low, UNIT);
  }
  function strike(x, y, half, colour) {
    return '<line x1="' + (x - half) + '" y1="' + (y + 3) + '" x2="' + (x + half) + '" y2="' + (y - 11) + '" style="stroke:' + colour + ';stroke-width:2"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = 1.8e-14 * (v.a === 1 ? NA : 1 / NA) * (v.b === 1 ? 1e-3 : 1e3), power = Math.floor(Math.log10(k));
      return { front: Math.round(k / Math.pow(10, power) * 10) / 10, power: power,
        say: v.a === 1 ? (v.b === 1 ? "both" : "first") : (v.b === 1 ? "second" : "none") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", mol = vi ? "phân tử" : "molecule", y = 62, r = 172;
      var many = "6" + (vi ? "," : ".") + "022 × 10²³", one = v.a === 1, two = v.b === 1;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += word(56, y + 5, (vi ? "1,8 × " : "1.8 × ") + "10⁻¹⁴", NUMBER) + fraction(148, y, 42, "cm³", mol + " s") + word(204, y + 5, "×");
      out += fraction(278, y, 62, one ? many : "1 mol", one ? "1 mol" : many) + word(352, y + 5, "×") + fraction(402, y, 38, two ? "1 L" : "1000 cm³", two ? "1000 cm³" : "1 L");
      out += word(278, one ? y - 26 : y + 38, mol, UNIT);
      if (one) out += strike(142, y + 20, 34, WHOLE) + strike(278, y - 26, 34, WHOLE);
      if (two) out += strike(148, y - 9, 18, NUMBER) + strike(418, y + 20, 18, NUMBER);
      var top = (two ? "L" : "cm³ cm³") + (one ? "" : " mol"), low = (one ? "mol" : mol + " " + mol) + (two ? "" : " L") + " s";
      out += word(72, r + 5, "=") + word(146, r + 5, (vi ? m.front.toFixed(1).replace(".", ",") : m.front.toFixed(1)) + " × " + ten(m.power), NUMBER) + fraction(290, r, 86, top, low);
      return out;
    },
  };
})());
