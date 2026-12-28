/* F1, chapter 1: a power of ten in the head of a column, and the number in the cell that belongs to it. */
chbFigure("read-the-head", (function () {
  var W = 420, H = 230, NUMBER = "#2F6690", UNIT = "#B3471B", WHOLE = "#0F6868";
  var UP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹" };
  function ten(n) { return "10" + String(n).split("").map(function (d) { return UP[d]; }).join(""); }
  function cell(p) {
    var digits = "2296", k;
    if (p >= 3) { for (k = 3; k < p; k++) digits += "0"; return digits; }
    if (p >= 0) return digits.slice(0, p + 1) + "." + digits.slice(p + 1);
    var zeros = "";
    for (k = 1; k < -p; k++) zeros += "0";
    return "0." + zeros + digits;
  }
  function word(x, y, s, colour, size, anchor) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '" style="' + (colour ? "fill:" + colour + ";" : "") +
      "font-size:" + (size || 16) + 'px">' + s + "</text>";
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "n" },
    model: function (v) {
      var power = (v.side === 1 ? v.n : -v.n) - 9;
      return { power: power, say: power < -1 ? "small" : power > 2 ? "large" : "neat" };
    },
    draw: function (v, m, t) {
      var one = v.side === 1, top = one && v.n ? ten(v.n) + " D" : "D", low = !one && v.n ? ten(v.n) + " m²/s" : "m²/s", x = 120;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect x="12" y="24" width="216" height="140" class="axis" style="fill:none"/>';
      out += word(x, 56, top, WHOLE) + '<line class="axis" x1="' + (x - 62) + '" y1="66" x2="' + (x + 62) + '" y2="66"/>' + word(x, 87, low, UNIT);
      out += '<line class="axis" x1="20" y1="104" x2="220" y2="104"/>' + word(x, 141, cell(m.power), NUMBER, m.power < -14 ? 13 : 16);
      out += word(242, 72, t.lang === "vi" ? "tiêu đề" : "head", "", 14, "start") + word(242, 141, t.lang === "vi" ? "ô" : "cell", "", 14, "start");
      out += word(12, 200, t.lang === "vi" ? "D = 2,296 × 10⁻⁹ m²/s" : "D = 2.296 × 10⁻⁹ m²/s", WHOLE, 16, "start");
      return decimals(out, t);
    },
  };
})());
