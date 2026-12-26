/* F6, chapter 8: a carbon atom with four different neighbours, and the form after one or two swaps of corners. See figure.yaml. */
chbFigure("swap-two-corners", (function () {
  var S = chbSpace, W = 440, H = 250, INK = "#1F2328", STICK = "#5A6470", HAND = { 1: "#0F6868", "-1": "#B45309" };
  var COLOURS = { R: "#C0392B", B: "#2F6FB7", Y: "#D79A00", G: "#2F8F5B" }, PAIRS = [null, "RB", "RY", "RG", "BY", "BG", "YG"];
  var q = 2 * Math.SQRT2 / 3, PLACES = [0, 1, 2].map(function (k) { return [q * Math.sin(2 * k * Math.PI / 3), -1 / 3, q * Math.cos(2 * k * Math.PI / 3)]; });
  PLACES.unshift([0, 1, 0]);

  /* the letters on the four places after a swap of two letters */
  function swap(letters, pair) {
    return pair ? letters.map(function (k) { return k === pair[0] ? pair[1] : k === pair[1] ? pair[0] : k; }) : letters;
  }
  function hand(letters) {
    var p = "RBY".split("").map(function (k) { return PLACES[letters.indexOf(k)]; }), a = p[0], b = p[1], c = p[2];
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]) > 0 ? 1 : -1;
  }
  var FIRST = "RBYG".split("");
  function result(v) { return swap(swap(FIRST, PAIRS[v.one]), PAIRS[v.two]); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var now = result(v), n = (v.one ? 1 : 0) + (v.two ? 1 : 0), other = hand(now) !== hand(FIRST);
      return { swaps: n, moved: now.filter(function (k, i) { return k !== FIRST[i]; }).length, say: other ? "mirror" : n ? "again" : "first" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      [[FIRST, 20, 16, 104], [result(v), v.turn, v.tilt, 336]].forEach(function (d) {
        var o = { turn: d[1], tilt: d[2], cx: d[3], cy: 108, scale: 78 }, pieces = [], c = S.place([0, 0, 0], o, true);
        var at = PLACES.map(function (p) { return S.place(p, o, true); });
        for (var i = 0; i < 4; i++) for (var j = i + 1; j < 4; j++) {
          pieces.push({ z: Math.min(at[i].z, at[j].z) - 0.3, svg: '<line x1="' + t.f2(at[i].x) + '" y1="' + t.f2(at[i].y) + '" x2="' + t.f2(at[j].x) + '" y2="' + t.f2(at[j].y) + '" stroke-width="1" stroke-opacity="0.6" style="' + ink("stroke", STICK) + '"/>' });
        }
        at.forEach(function (p, k) {
          var dx = p.x - c.x, dy = p.y - c.y, far = Math.hypot(dx, dy), s = 11.5 / (far || 1), col = COLOURS[d[0][k]];
          if (far > 24) pieces.push({ z: p.z / 2 - 0.05, svg: '<line x1="' + t.f2(c.x + s * dx) + '" y1="' + t.f2(c.y + s * dy) + '" x2="' + t.f2(p.x - s * dx) + '" y2="' + t.f2(p.y - s * dy) + '" stroke-width="4" style="' + ink("stroke", STICK) + '"/>' });
          pieces.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="13" fill="' + col + '"/><text x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 5) + '" text-anchor="middle" font-size="14" fill="' + (d[0][k] === "Y" ? INK : "#FFFFFF") + '">' + d[0][k] + "</text>" });
        });
        pieces.push({ z: 0, svg: '<circle cx="' + c.x + '" cy="' + c.y + '" r="12" fill="#43474D"/><text x="' + c.x + '" y="' + (c.y + 5) + '" text-anchor="middle" font-size="14" fill="#FFFFFF">C</text>' });
        out.push(S.paint(pieces));
      });
      function say(x, y, words, colour) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle" style="font-size:14px' + (colour ? ";" + ink("fill", colour) : "") + '">' + words + "</text>"); }
      say(104, 238, vi ? "dạng đầu" : "first form", HAND[1]);
      say(336, 238, m.say === "mirror" ? (vi ? "dạng trong gương" : "mirror form") : (vi ? "dạng đầu" : "first form"), HAND[m.say === "mirror" ? -1 : 1]);
      [v.one, v.two].forEach(function (n, k) { if (n) say(220, 92 + 24 * k, PAIRS[n][0] + " ↔ " + PAIRS[n][1]); });
      return out.join("");
    },
  };
})());
