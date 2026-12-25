/* F6, chapter 8: two or three marks on a ring of six equal places, and the heap to which the pattern belongs. See figure.yaml. */
chbFigure("ring-count", (function () {
  var W = 440, H = 230, BLUE = "#1D4ED8", INK = "#5A6470";
  var HEAPS = { "0,1": "ortho", "0,2": "meta", "0,3": "para", "0,1,2": "row", "0,1,3": "steps", "0,2,4": "second" };
  var WORDS = { ortho: ["neighbours", "cạnh nhau"], meta: ["one between", "cách một chỗ"], para: ["opposite", "đối diện"],
    row: ["three in a row", "ba chỗ liền nhau"], steps: ["steps 1, 2, 3", "bước 1, 2, 3"], second: ["every second", "cách đều nhau"] };

  function byNumber(a, b) { return a - b; }
  /* the smallest name of a pattern among all its turns, and those of its back */
  function pattern(marks) {
    var best = "9";
    [1, -1].forEach(function (s) {
      for (var k = 0; k < 6; k++) {
        var name = marks.map(function (p) { return (s * p + k + 12) % 6; }).sort(byNumber).join(",");
        if (name < best) best = name;
      }
    });
    return best;
  }
  function ways(size) {
    var all = [];
    for (var a = 0; a < 6; a++) for (var b = a + 1; b < 6; b++) { if (size === 2) all.push([a, b]); else for (var c = b + 1; c < 6; c++) all.push([a, b, c]); }
    return all;
  }
  function marksOf(v) { return [v.a - 1, v.b - 1].concat(v.c ? [v.c - 1] : []); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var marks = marksOf(v), clash = marks.some(function (p, i) { return marks.indexOf(p) !== i; }), all = ways(marks.length), name = pattern(marks);
      return { marks: marks.length, heap: clash ? 0 : all.filter(function (w) { return pattern(w) === name; }).length, all: all.length, say: clash ? "clash" : HEAPS[name] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = t.lang === "vi" ? 1 : 0, marks = marksOf(v);
      function ring(cx, cy, r, on, disc, colour, numbers) {
        var at = [0, 1, 2, 3, 4, 5].map(function (k) { return [cx + r * Math.sin(k * Math.PI / 3), cy - r * Math.cos(k * Math.PI / 3)]; });
        out.push('<path fill="none" stroke-width="' + (disc > 8 ? 2 : 1.3) + '" style="' + ink("stroke", colour) + '" d="M' + at.map(function (p) { return t.f2(p[0]) + " " + t.f2(p[1]); }).join("L") + 'Z"/>');
        at.forEach(function (p, k) {
          var full = on.indexOf(k) >= 0;
          if (full) out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + disc + '" stroke-width="1" style="' + ink("fill", colour) + ";" + ink("stroke", colour) + '"/>');
          else if (numbers) out.push('<circle class="bg" cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="3.5" stroke-width="1.3" style="' + ink("stroke", colour) + '"/>');
          if (numbers) out.push('<text class="lab" x="' + t.f2(cx + (r + 22) * Math.sin(k * Math.PI / 3)) + '" y="' + t.f2(cy - (r + 22) * Math.cos(k * Math.PI / 3) + 4.5) + '" text-anchor="middle" style="font-size:13px">' + (k + 1) + "</text>");
        });
      }
      ring(108, 115, 72, marks, 10, BLUE, true);
      (marks.length === 2 ? ["0,1", "0,2", "0,3"] : ["0,1,2", "0,1,3", "0,2,4"]).forEach(function (key, k) {
        var y = 42 + 73 * k, here = m.say === HEAPS[key];
        out.push('<rect x="232" y="' + (y - 33) + '" width="200" height="66" rx="5" stroke-width="' + (here ? 2.4 : 0.8) + '" style="fill:none;' + ink("stroke", here ? BLUE : INK) + '"/>');
        ring(268, y, 22, key.split(",").map(Number), 5, here ? BLUE : INK, false);
        out.push('<text class="lab" x="306" y="' + (y + 5) + '" style="font-size:14px">' + WORDS[HEAPS[key]][n] + "</text>");
      });
      return out.join("");
    },
  };
})());
