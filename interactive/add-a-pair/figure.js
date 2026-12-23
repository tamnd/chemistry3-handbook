/* S14, chapter 4: one, two or three pairs between two atoms. A ruler in picometres lies under the nuclei, and the price is a bar. */
chbFigure("add-a-pair", (function () {
  var W = 420, H = 250, X = 60, K = 1.7, Y = 78, PAIR = "#0F6868", PRICE = "#B45309";
  /* the two letters, then length in pm and price in eV for one, two and three pairs */
  var BOND = [
    { a: "C", b: "C", list: [[153.6, 3.43], [133.9, 6.11], [120.3, 8.40]] },
    { a: "C", b: "O", list: [[142.7, 3.39], [116.2, 8.34], [112.8, 11.16]] },
    { a: "O", b: "O", list: [[145.2, 1.49], [120.8, 5.17]] }
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function now(v) {
    var b = BOND[v.atoms - 1], n = Math.min(v.pairs, b.list.length);
    return { b: b, n: n, length: b.list[n - 1][0], price: b.list[n - 1][1] };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = now(v);
      return { length: s.length, price: s.price, each: s.price / s.n, say: v.pairs > s.n ? "stop" : ["one", "closer", "three"][s.n - 1] };
    },
    draw: function (v, m, t) {
      var s = now(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = X + K * s.length, k, y, p;
      for (k = 0; k < s.n; k++) {
        y = Y + 9 * (k - (s.n - 1) / 2);
        out += '<line stroke-width="3" ' + ink("stroke", PAIR) + ' x1="' + (X + 22) + '" y1="' + t.f2(y) + '" x2="' + t.f2(x - 22) + '" y2="' + t.f2(y) + '"/>';
      }
      [[X, s.b.a], [x, s.b.b]].forEach(function (q) {
        out += '<circle class="axis" r="20" cx="' + t.f2(q[0]) + '" cy="' + Y + '"/><text class="lab" style="font-size:18px" x="' + t.f2(q[0]) + '" y="' + (Y + 6) + '" text-anchor="middle">' + q[1] + "</text>";
        out += '<line class="tick" stroke-dasharray="3 3" x1="' + t.f2(q[0]) + '" x2="' + t.f2(q[0]) + '" y1="' + (Y + 22) + '" y2="128"/>';
      });
      out += '<line class="tick" x1="' + X + '" x2="' + (X + K * 170) + '" y1="128" y2="128"/>';
      for (k = 0; k <= 170; k += 10) {
        p = t.f2(X + K * k);
        out += '<line class="tick" x1="' + p + '" x2="' + p + '" y1="128" y2="' + (k % 50 ? 133 : 138) + '"/>';
        if (k % 50 === 0) out += '<text class="num" x="' + p + '" y="152" text-anchor="middle">' + k + (k === 150 ? " pm" : "") + "</text>";
      }
      for (k = 0; k < s.n; k++) {
        out += '<rect opacity="' + (0.9 - 0.22 * k) + '" ' + ink("fill", PRICE) + ' x="' + t.f2(X + 28 * (k ? s.b.list[k - 1][1] : 0)) + '" y="182" height="20" width="' + t.f2(28 * (s.b.list[k][1] - (k ? s.b.list[k - 1][1] : 0)) - 1.5) + '"/>';
      }
      out += '<line class="tick" x1="' + X + '" x2="' + (X + 28 * 12) + '" y1="208" y2="208"/>';
      for (k = 0; k <= 12; k += 3) {
        p = X + 28 * k;
        out += '<line class="tick" x1="' + p + '" x2="' + p + '" y1="208" y2="213"/><text class="num" x="' + p + '" y="228" text-anchor="middle">' + k + (k === 12 ? " eV" : "") + "</text>";
      }
      return out;
    }
  };
})());
