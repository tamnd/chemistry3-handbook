/* F3, chapter 2: 7682 L times 1.77 lb/L times 0.45359237 kg/lb as a row of tiles. A unit that stands on top and below is crossed out. */
chbFigure("units-cancel", (function () {
  var W = 440, H = 150, INK = { L: "#8A5A00", lb: "#B3471B", kg: "#4C7391" }, KG = 0.45359237;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '"' + (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour) {
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke-width="1.6" ' + (colour ? 'style="' + ink("stroke", colour) + '"' : 'class="axis"') + "/>";
  }
  function tile(x, y, number, unit, gone) {        // the number ends at x, and the tile with the unit begins behind it
    return text("num", x, y + 4, number, "end") +
      '<rect x="' + (x + 5) + '" y="' + (y - 11) + '" width="28" height="22" rx="4" style="' + ink("stroke", INK[unit]) + ";" + ink("fill", INK[unit]) +
      ";fill-opacity:" + (gone ? 0 : 0.25) + '"/>' + text("lab", x + 19, y + 4, unit, "middle", INK[unit]) + (gone ? line(x + 2, y + 13, x + 36, y - 13, INK[unit]) : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 7682;
      if (v.s > 0) { a *= 1.77; }
      if (v.s > 1) { a *= v.h ? 1 / KG : KG; }
      return { value: a, say: v.s === 0 ? "start" : v.s === 1 ? "pounds" : v.h ? "head" : "kilos" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], good = v.s > 1 && !v.h, y = 60;
      out.push(tile(44, y - 17, "7682", "L", v.s > 0));
      if (v.s > 0) {
        out.push(text("lab", 97, y + 4, "×"), line(110, y, 196, y));
        out.push(tile(154, y - 17, t.num(1.77, 2), "lb", good), tile(154, y + 17, "1", "L", true));
      }
      if (v.s > 1) {
        out.push(text("lab", 212, y + 4, "×"), line(226, y, 330, y));
        out.push(tile(288, v.h ? y + 17 : y - 17, t.num(0.4536, 4), "kg", false), tile(288, v.h ? y - 17 : y + 17, "1", "lb", good));
      }
      out.push(text("lab", 12, 128, "=", "start"), text("num", 74, 128, t.num(m.value, 0), "end"));
      out.push(text("lab", 82, 128, ["L", "lb", v.h ? "lb × lb / kg" : "kg"][v.s], "start", [INK.L, INK.lb, v.h ? INK.lb : INK.kg][v.s]));
      return out.join("");
    },
  };
})());
