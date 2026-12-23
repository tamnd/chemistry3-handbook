/* O1, chapter 8: sixty molecules that exchange their iodine. A small fixed random rule (Park and Miller) picks the molecules. */
chbFigure("two-clocks-run", (function () {
  var W = 420, H = 270, N = 60, HAND = "#1D4ED8", TURNED = "#BE123C";
  function run(v) {
    var u = (1939 + v.run) * 7919, right = [], fresh = [], i, k;
    for (i = 0; i < N; i++) { right.push(1); fresh.push(0); }
    for (k = 0; k < v.acts; k++) {
      u = u * 16807 % 2147483647;
      i = u % N;
      u = u * 16807 % 2147483647;
      if (v.rule === 1 || u % 2 === 0) right[i] = 1 - right[i];
      fresh[i] = 1;
    }
    return { right: right, fresh: fresh };
  }
  function sum(a) { return a.reduce(function (s, x) { return s + x; }, 0); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = run(v), r = sum(s.right);
      return { fresh: sum(s.fresh), turned: N - r, left: 100 * (2 * r - N) / N, want: 100 * Math.exp((v.rule === 1 ? -2 : -1) * v.acts / N),
        say: v.acts === 0 ? "start" : v.rule === 1 ? "each" : "half" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = run(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = 0; i < N; i++) {
        var side = s.right[i] ? 1 : -1, x = 32 + 39.5 * (i % 10), y = 20 + 28 * Math.floor(i / 10), c = s.right[i] ? HAND : TURNED;
        out.push('<line x1="' + x + '" y1="' + y + '" x2="' + (x + 14 * side) + '" y2="' + y + '" stroke="' + c + '" stroke-width="2"/>');
        out.push('<circle cx="' + x + '" cy="' + y + '" r="7" fill="' + c + '"/>');
        out.push('<circle cx="' + (x + 13 * side) + '" cy="' + y + '" r="4.2" stroke="' + c + '" stroke-width="1.4" ' +
          (s.fresh[i] ? 'fill="' + c + '"' : 'fill="#FFFFFF"') + "/>");
      }
      var X0 = 150, X1 = 380, X = function (q) { return X0 + (X1 - X0) * q; };
      [[190, vi ? "iodine mới" : "new iodine", m.fresh / N, null], [218, vi ? "góc quay còn lại" : "rotation left", m.left / 100, m.want / 100]].forEach(function (b) {
        out.push(text("lab", X0 - 8, b[0] + 4, b[1], "end"));
        out.push('<rect class="fill-grid" x="' + X0 + '" y="' + (b[0] - 7) + '" width="' + (X1 - X0) + '" height="14"/>');
        out.push('<rect class="fill-ink" x="' + X0 + '" y="' + (b[0] - 7) + '" width="' + t.f2((X1 - X0) * Math.max(b[2], 0)) + '" height="14"/>');
        if (b[3] !== null) out.push('<line x1="' + t.f2(X(b[3])) + '" y1="' + (b[0] - 11) + '" x2="' + t.f2(X(b[3])) + '" y2="' + (b[0] + 11) + '" stroke="' + TURNED + '" stroke-width="2.4"/>');
      });
      [0, 0.5, 1].forEach(function (q) { out.push(text("num", X(q), 242, t.num(100 * q, 0) + " %")); });
      out.push(text("num", X1, 260, vi ? "vạch đỏ: quy tắc cho rất nhiều phân tử" : "red mark: the rule for many molecules", "end"));
      return out.join("");
    },
  };
})());
