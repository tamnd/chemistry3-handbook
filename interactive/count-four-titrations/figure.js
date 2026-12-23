/* A1, chapter 8: four titrations as rows of electrons, step by step; see figure.yaml. */
chbFigure("count-four-titrations", (function () {
  var W = 420, H = 210, FIRST = "#1D4ED8", LAST = "#B45309", GREY = "#374151", GOLD = "#F2A33A", EDGE = "#7C3E05";
  /* the name, its electrons, whether it gives them, the middlemen, the last particle, the electrons of one of these */
  var ROWS = [["oxygen", 4, false, ["manganese", "iodine"], "thiosulfate", 1, "oxygen"], ["dichromate", 6, false, ["iodine"], "thiosulfate", 1, "dichromate"],
    ["permanganate", 5, false, ["iodine"], "thiosulfate", 1, "permanganate"], ["vitamin C", 2, true, [], "iodine", 2, "vitamin"]];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, colour) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle" style="' + ink("fill", colour) + '">' + s + "</text>"; }
  function box(x, y, w, h, colour) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="6" fill="' + colour + '" fill-opacity="0.1" stroke-width="1.6" style="' + ink("stroke", colour) + '"/>';
  }
  function dot(x, y, full) {
    return full ? '<circle cx="' + x + '" cy="' + y + '" r="6" fill="' + GOLD + '" stroke="' + EDGE + '" stroke-width="1.2"/>'
      : '<circle cx="' + x + '" cy="' + y + '" r="6" fill="none" stroke-width="1.6" stroke-dasharray="3 2.4" style="' + ink("stroke", "#A8601A") + '"/>';
  }
  function way(a, b, y) { return '<line x1="' + a + '" y1="' + y + '" x2="' + b + '" y2="' + y + '" stroke-width="1.4" style="' + ink("stroke", GREY) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = ROWS[v.which - 1];
      return { electrons: v.stage > 0 ? r[1] : 0, last: v.stage > 2 ? r[1] / r[5] : 0,
        say: v.stage === 0 ? "ask" : v.stage === 1 ? "first" : v.stage === 2 ? (r[3].length ? "middle" : "nobody") : r[6] };
    },
    draw: function (v, m, t) {
      var r = ROWS[v.which - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, j, n = r[1], x;
      out.push(box(12, 40, 124, 66, FIRST), word(74, 63, r[0], FIRST), word(74, 26, vi ? "một hạt" : "one particle", GREY));
      if (v.stage > 0) for (k = 0; k < n; k++) out.push(dot(74 + (k - (n - 1) / 2) * 17, 86, r[2]));
      if (v.stage > 1) {
        r[3].forEach(function (name, i) {
          var y = r[3].length === 1 ? 73 : 52 + 48 * i;
          out.push(box(170, y - 16, 92, 32, GREY), word(216, y + 5, name, GREY));
          if (i === 0) out.push(way(138, 168, y));
          if (i > 0) out.push('<line x1="216" y1="70" x2="216" y2="82" stroke-width="1.4" style="' + ink("stroke", GREY) + '"/>');
          if (i === r[3].length - 1) out.push(way(264, 292, y));
        });
        if (!r[3].length) out.push(way(138, 292, 73));
      }
      if (v.stage > 2) {
        for (k = 0; k < m.last; k++) {
          x = 352 + (k % 3 - (Math.min(3, m.last) - 1) / 2) * 34;
          j = r[5] === 2 ? 40 : 26;
          out.push(box(x - j / 2, 50 + 34 * Math.floor(k / 3), j, 26, LAST));
          for (j = 0; j < r[5]; j++) out.push(dot(x + (j - (r[5] - 1) / 2) * 16, 63 + 34 * Math.floor(k / 3), !r[2]));
        }
        out.push(word(352, 26, m.last + " " + r[4], LAST));
        out.push(word(W / 2, 172, r[1] + " / " + r[5] + " = " + m.last, GREY));
      } else {
        out.push(word(352, 78, "?", LAST));
      }
      return out.join("");
    },
  };
})());
