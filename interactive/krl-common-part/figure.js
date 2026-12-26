/* F6, chapter 7: which brick goes into six shares of chlorine? See figure.yaml. */
chbFigure("krl-common-part", (function () {
  var W = 460, H = 236, GREY = "#6B7280", GREEN = "#2F8F4E", ORANGE = "#B45309", X0 = 150, UNIT = 1.17;
  // name, name in Vietnamese, chlorine in one molecule
  var ROWS = [
    ["chlorine, the free gas", "khí chlorine tự do", 71],
    ["hydrogen chloride", "hydrogen chloride", 35.5],
    ["mercury(II) chloride", "thủy ngân(II) chloride", 71],
    ["arsenic(III) chloride", "arsenic(III) chloride", 106.5],
    ["tin(IV) chloride", "thiếc(IV) chloride", 142],
    ["iron(III) chloride", "sắt(III) chloride", 213]
  ];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  function whole(value, brick) { return Math.floor(value / brick + 1e-6); }
  function good(value, brick) { var n = Math.round(value / brick); return n >= 1 && Math.abs(value / brick - n) < 1e-6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = ROWS.filter(function (r) { return good(r[2], v.brick); }).length;
      return { fits: n, say: n === 6 ? (Math.abs(v.brick - 35.5) < 1e-6 ? "largest" : "half") : n ? "some" : "none" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function line(p, q, r, s, more) { out.push('<line x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      function piece(x, y, length, hex, lit) {
        out.push('<rect x="' + t.f2(x) + '" y="' + y + '" width="' + t.f2(UNIT * length) + '" height="20" fill="' + hex + '" fill-opacity="' + (lit ? 0.6 : 0.14) + '" stroke-width="1" ' + ink("stroke", hex) + "/>");
      }
      words(X0 - 8, 21, vi ? "viên gạch" : "the brick", 'text-anchor="end" font-weight="bold"');
      piece(X0, 6, v.brick, GREY, true);
      words(X0 + UNIT * v.brick + 7, 21, t.num(v.brick, 2), 'font-weight="bold"');
      ROWS.forEach(function (r, k) {
        var y = 44 + 31 * k, ok = good(r[2], v.brick), n = whole(r[2], v.brick), rest = r[2] - n * v.brick;
        words(X0 - 8, y + 15, vi ? r[1] : r[0], 'text-anchor="end"');
        for (var q = 0; q < n; q++) piece(X0 + UNIT * v.brick * q, y, v.brick, GREEN, ok);
        if (!ok) piece(X0 + UNIT * v.brick * n, y, rest, ORANGE, true);
        words(X0 + UNIT * r[2] + 7, y + 15, t.num(r[2], r[2] % 1 ? 1 : 0), ok ? 'font-weight="bold" ' + ink("fill", GREEN) : "");
      });
      line(X0, 38, X0, 226, 'stroke="' + GREY + '" stroke-width="1"');
      return out.join("");
    },
  };
})());
