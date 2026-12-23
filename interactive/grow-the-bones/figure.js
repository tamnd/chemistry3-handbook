/* A1, chapter 13: the fishbone of one result grows with the seven verbs. CAUSE has the verb, the large bone and the words of each small bone, and OPEN the doubts that
   have no number yet. */
chbFigure("grow-the-bones", (function () {
  var W = 420, H = 366, Y = 196, HEAD = 334, HIGH = 104, LEAN = 26, RED = "#BE123C";
  var VERB = { en: ["ask", "sample", "prepare", "separate", "measure", "compare", "tell"], vi: ["hỏi", "lấy mẫu", "chuẩn bị", "tách", "đo", "so sánh", "trả lời"] };
  var BONE = [
    { en: "iodine", vi: "iodine", x: 160, up: 1, ink: "#7C3AED", arm: 124 }, { en: "end point", vi: "điểm cuối", x: 320, up: 1, ink: "#0369A1", arm: 122 },
    { en: "glass", vi: "thủy tinh", x: 160, up: -1, ink: "#57606A", arm: 124 }, { en: "repeats", vi: "lặp lại", x: 320, up: -1, ink: "#0F766E", arm: 122 },
  ];
  var CAUSE = [
    [6, 0, "the salt", "muối chuẩn"], [6, 0, "scatter of the runs", "độ tản các lần đo"], [6, 0, "glass, comparison", "thủy tinh, so sánh"], [6, 0, "the time", "thời gian"],
    [5, 1, "the liquid is cloudy", "chất lỏng đục"], [5, 1, "the person's eye", "mắt người đo"],
    [3, 2, "the flask", "bình định mức"], [3, 2, "the pipette", "pipet"], [5, 2, "marks of the burette", "vạch của buret"],
    [2, 3, "the tablets", "các viên thuốc"], [5, 3, "the last drop", "giọt cuối"], [5, 3, "the scale", "cách đọc thang"],
  ];
  var OPEN = [[1, "another box", "hộp khác"], [3, "a loss", "bị mất"], [4, "other substances", "chất khác"]];

  function seen(v) { return function (c) { return c[0] <= v.verb && c[0] !== v.left; }; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var small = CAUSE.filter(seen(v)), large = {};
      small.forEach(function (c) { large[c[1]] = 1; });
      return { large: Object.keys(large).length, small: small.length, none: OPEN.filter(seen(v)).length,
        say: v.left > 0 && v.left <= v.verb ? "left" : v.verb ? VERB.en[v.verb - 1] : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", say = vi ? "vi" : "en", see = seen(v), f2 = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = 6;
      function text(a, b, s, size, at, ink) {
        out.push('<text class="lab" x="' + f2(a) + '" y="' + f2(b) + '" text-anchor="' + (at || "start") + '" style="font-size:' + size + "px" + (ink ? ";fill:" + ink : "") + '">' + s + "</text>");
      }
      function box(a, b, w, h, ink, pale, more) { out.push('<rect x="' + f2(a) + '" y="' + f2(b) + '" width="' + w + '" height="' + h + '" rx="4" fill="' + pale + '" stroke="' + ink + '" ' + (more || "") + "/>"); }
      function arrow(a, b, c, d, ink, w) {
        var l = Math.hypot(c - a, d - b), p = (c - a) / l, q = (d - b) / l, r = 4 + 1.6 * w;
        out.push('<path fill="none" stroke="' + ink + '" stroke-width="' + w + '" d="M' + f2(a) + " " + f2(b) + "L" + f2(c - r * p) + " " + f2(d - r * q) + '"/><path fill="' + ink + '" d="M' + f2(c) + " " + f2(d) +
          "L" + f2(c - r * p - 0.45 * r * q) + " " + f2(d - r * q + 0.45 * r * p) + "L" + f2(c - r * p + 0.45 * r * q) + " " + f2(d - r * q - 0.45 * r * p) + 'Z"/>');
      }
      VERB[say].forEach(function (s, i) {
        var lit = i < v.verb, skip = i + 1 === v.left, here = i + 1 === v.verb;
        box(x, 8, 55, 24, skip ? RED : "#57606A", lit && !skip ? "#CCE3DF" : "#FFFFFF", 'stroke-width="' + (here ? 2.4 : 1) + '"' + (skip ? ' stroke-dasharray="4 3"' : ""));
        text(x + 27.5, 24.5, s, 12, "middle");
        x += 58.8;
      });
      arrow(8, Y, HEAD, Y, "#1F2328", 2.4);
      box(HEAD + 1, Y - 21, 82, 42, "#0F766E", "#DDEBE9", 'stroke-width="1.6"');
      text(HEAD + 42, Y - 4, "vitamin C", 13, "middle"); text(HEAD + 42, Y + 13, vi ? "trong một viên" : "in a tablet", vi ? 12 : 13, "middle");
      BONE.forEach(function (b, k) {
        var all = CAUSE.filter(function (c) { return c[1] === k; }), end = Y - b.up * HIGH, top = b.up > 0 ? end - 22 : end;
        if (!all.some(see)) return;
        arrow(b.x - LEAN, end, b.x, Y - 2 * b.up, b.ink, 2);
        box(b.x - LEAN - 34, top, 68, 22, b.ink, "#FFFFFF", 'stroke-width="1.4"');
        text(b.x - LEAN, top + 15.5, b[say], 13, "middle");
        all.forEach(function (c, i) {
          var up = HIGH * (1 - (i + 0.78) / (all.length + 0.3)), px = b.x - LEAN * up / HIGH, py = Y - b.up * up;
          if (!see(c)) return;
          arrow(px - b.arm, py, px - 1, py, b.ink, 1);
          text(px - b.arm, py - 4, c[vi ? 3 : 2], 12);
        });
      });
      x = 8;
      if (m.none) text(x, H - 13, vi ? "chưa có số:" : "no number yet:", 12, "start", RED);
      x = vi ? 76 : 92;
      OPEN.filter(see).forEach(function (c) {
        var s = c[vi ? 2 : 1], w = Math.round(6.4 * s.length + 14);
        box(x, H - 29, w, 23, RED, "#FFFFFF", 'stroke-dasharray="4 3"'); text(x + w / 2, H - 13, s, 12, "middle");
        x += w + 7;
      });
      return out.join("");
    },
  };
})());
