/* S13, chapter 3: three rows of particles. Only the number of protons changes the name of the element. */
chbFigure("turn-one-number", (function () {
  var W = 400, H = 210, PROTON = "#BE123C", NEUTRON = "#6B7280", ELECTRON = "#1D4ED8";
  var NAMES = { en: ["boron", "carbon", "nitrogen", "oxygen"], vi: ["boron", "carbon", "nitrogen", "oxygen"] }, SYMBOLS = ["B", "C", "N", "O"];
  var WORDS = { en: ["protons", "neutrons", "electrons"], vi: ["proton", "neutron", "electron"] };

  function row(t, n, y, colour, sign, word) {
    var out = '<text class="lab" x="14" y="' + (y + 4) + '">' + n + " " + word + "</text>", k, x;
    for (k = 0; k < n; k++) {
      x = 120 + 21 * k;
      out += '<circle cx="' + x + '" cy="' + y + '" r="8.5" style="fill:' + colour + '"/>';
      if (sign) out += '<path d="M' + (x - 4.5) + " " + y + "h9" + (sign > 0 ? "M" + x + " " + (y - 4.5) + "v9" : "") + '" style="stroke:#fff;stroke-width:1.8;fill:none"/>';
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { a: v.p + v.n, charge: v.p - v.e, say: v.p !== 6 ? "other" : v.e !== 6 ? "ion" : "atom" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, names = NAMES[t.lang] || NAMES.en, q = Math.abs(m.charge), new_ = v.p !== 6;
      var charge = q ? (q > 1 ? q : "") + (m.charge > 0 ? "+" : "−") : "";
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        row(t, v.p, 30, PROTON, 1, w[0]) + row(t, v.n, 65, NEUTRON, 0, w[1]) + row(t, v.e, 100, ELECTRON, -1, w[2]) +
        '<text class="lab" style="font-size:38px' + (new_ ? ";fill:var(--accent, #0f6868)" : "") + '" x="200" y="165" text-anchor="middle">' + SYMBOLS[v.p - 5] + "</text>" +
        '<text class="lab" style="font-size:16px" x="172" y="142" text-anchor="end">' + m.a + '</text><text class="lab" style="font-size:16px" x="172" y="172" text-anchor="end">' + v.p + "</text>" +
        '<text class="lab" style="font-size:18px" x="222" y="142">' + charge + "</text>" +
        '<text class="lab" style="font-size:16px" x="200" y="196" text-anchor="middle">' + names[v.p - 5] + "</text>";
    }
  };
})());
