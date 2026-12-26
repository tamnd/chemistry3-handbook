/* B3, chapter 4: a hundred million letters and three gates, with the shares 1 in 100,000, 1 in 100 and 1 in 1000. A dot is a wrong letter that is left.
   The still twin is figs/B3/b3-04-three-tests.py. */
chbFigure("three-tests", (function () {
  var W = 440, H = 240, RED = "#BE123C", GATE = "#0F6868", LEFT = [1000, 10, 0.01];
  var TEN = [[1, 8], [3, 3], [4, 7], [6, 9], [7, 1], [9, 6], [0, 4], [2, 0], [5, 5], [8, 3]];
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle">' + s + "</text>"; }
  function dot(x, y, r) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" ' + mix("fill", RED) + "/>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { wrong: LEFT[v.step - 1], one: [1e5, 1e7, 1e10][v.step - 1], say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j;
      [vi ? "túi chọn chữ" : "the pocket", vi ? "nhìn lần hai" : "the second look", vi ? "khâu sửa chữa" : "the repair"].forEach(function (name, k) {
        var x = 12 + 144 * k, on = v.step > k, a = x + 18, box = 108;
        out += text(x + 62, 24, name);
        out += '<g opacity="' + (on ? 1 : 0.3) + '"><rect x="' + x + '" y="40" width="11" height="62" ' + mix("fill", GATE) + '/><rect x="' + x + '" y="112" width="11" height="62" ' + mix("fill", GATE) + "/>";
        out += '<rect x="' + a + '" y="46" width="' + box + '" height="122" rx="4" fill="none" stroke-width="1.4" ' + mix("stroke", on ? RED : "#64748B") + "/></g>";
        if (on && k === 0) for (i = 0; i < 40; i++) for (j = 0; j < 25; j++) out += dot(a + 5 + 98 * i / 39, 54 + 106 * j / 24, 0.9);
        if (on && k === 1) TEN.forEach(function (p) { out += dot(a + 12 + 84 * p[0] / 9, 60 + 92 * p[1] / 9, 3.2); });
        if (on && k === 2) out += '<circle cx="' + (a + 54) + '" cy="100" r="6" fill="none" stroke-width="1.6" stroke-dasharray="3 2" ' + mix("stroke", RED) + "/>" + text(a + 54, 128, vi ? "1 trong 100 mẻ" : "1 batch in 100");
        out += text(x + 64, 192, on ? [1000, 10, vi ? "0,01" : "0.01"][k] + (vi ? " chữ sai" : " wrong") : "?");
      });
      return out + text(W / 2, 224, vi ? "bắt đầu với 100 triệu chữ" : "100 million letters at the start");
    },
  };
})());
