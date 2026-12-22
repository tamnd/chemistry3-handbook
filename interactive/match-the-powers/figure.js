/* F1, chapter 1: blocks of metres and seconds for a product of powers of x and D; equal blocks above and below cancel. */
chbFigure("match-the-powers", (function () {
  var W = 440, H = 276, METRE = "#2F6690", SECOND = "#B3471B", WHOLE = "#0F6868", MID = 152, STEP = 16;
  var UP = { "-": "⁻", 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷" };
  function word(x, y, s, colour, size) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle" style="' + (colour ? "fill:" + colour + ";" : "") + "font-size:" + (size || 15) + 'px">' + s + "</text>";
  }
  function power(name, n) { return n === 0 ? "" : name + (n === 1 ? "" : String(n).split("").map(function (d) { return UP[d]; }).join("")); }
  function block(x, up, k, letter, colour) {
    var y = up ? MID - 4 - STEP * (k + 1) : MID + 4 + STEP * k;
    return '<rect x="' + (x - 17) + '" y="' + y + '" width="34" height="' + (STEP - 2) + '" style="fill:' + colour + '"/>' +
      '<text x="' + x + '" y="' + (y + 11.5) + '" text-anchor="middle" style="fill:#FFFFFF;font-size:12px">' + letter + "</text>";
  }
  function stack(x, n, letter, colour) {
    for (var k = 0, out = ""; k < Math.abs(n); k++) out += block(x, n > 0, k, letter, colour);
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var metre = v.a + 2 * v.b, second = v.b === 0 ? 0 : -v.b;
      return { metre: metre, second: second, say: metre === 0 && second === 1 ? "time" : second === 1 ? "metre" : metre === 0 ? "second" : "both" };
    },
    draw: function (v, m, t) {
      var done = m.say === "time", all = (power("m", m.metre) + " " + power("s", m.second)).trim() || "1";
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += word(60, 20, power("x", v.a) || "1") + word(168, 20, power("D", v.b) || "1") + word(114, 20, "×") + word(232, 20, "=") + word(340, 20, all, done ? WHOLE : "", 17);
      out += '<line class="axis" x1="14" y1="' + MID + '" x2="426" y2="' + MID + '"/>';
      out += stack(60, v.a, "m", METRE) + stack(148, 2 * v.b, "m", METRE) + stack(190, -v.b, "s", SECOND);
      if (done) out += '<rect x="276" y="' + (MID - 52) + '" width="128" height="104" rx="8" style="fill:none;stroke:' + WHOLE + ';stroke-width:2.5"/>';
      out += stack(318, m.metre, "m", METRE) + stack(362, m.second, "s", SECOND);
      return out;
    },
  };
})());
