/* B3, chapter 12: all double strands after each cycle of a PCR that begins with one. The program follows every strand:
   a copy begins at its primer and ends where its pattern ends. The still twin is figs/B3/b3-12-first-seen-in-cycle-three.py. */
chbFigure("first-seen-in-cycle-three", (function () {
  var W = 440, H = 300, LEFT = 0.32, RIGHT = 0.68, INK = { old: "#7C8592", long: "#7C93E0", short: "#1E3A8A" };
  var KIND = { en: ["old", "one set end", "two set ends"], vi: ["mạch cũ", "một đầu định sẵn", "hai đầu định sẵn"] };
  function copy(s) {
    return s.up ? { kind: s.a === LEFT ? "short" : "long", a: s.a, b: RIGHT, up: false } : { kind: s.b === RIGHT ? "short" : "long", a: LEFT, b: s.b, up: true };
  }
  function after(n) {
    var now = [[{ kind: "old", a: 0, b: 1, up: true }, { kind: "old", a: 0, b: 1, up: false }]];
    for (var k = 0; k < n; k++) {
      var next = [];
      now.forEach(function (pair) { pair.forEach(function (s) { next.push([s, copy(s)]); }); });
      now = next;
    }
    return now;
  }
  function both(pair) { return pair[0].kind === "short" && pair[1].kind === "short"; }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function strand(s, x, y, w, faint, head) {
    var a = x + w * s.a, b = x + w * s.b, d = "M" + a.toFixed(1) + " " + y.toFixed(1) + "H" + b.toFixed(1);
    d += s.up ? "l" + -head + " " + -head : "M" + a.toFixed(1) + " " + y.toFixed(1) + "l" + head + " " + head;
    return '<path fill="none" stroke-width="2.4" ' + mix("stroke", INK[s.kind]) + (faint ? ' opacity="0.22"' : "") + ' d="' + d + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = { old: 0, long: 0, short: 0 }, all = after(v.cycle), whole = all.filter(both).length;
      all.forEach(function (pair) { pair.forEach(function (s) { n[s.kind]++; }); });
      return { old: n.old, long: n.long, short: n.short, whole: whole, say: v.cycle === 0 ? "start" : v.cycle === 1 ? "one" : v.cycle === 2 ? "two" : v.cycle === 3 ? "three" : "later" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? "vi" : "en", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', all = after(v.cycle);
      var rank = { old: 0, long: 1, short: 2 };
      all.sort(function (p, q) { return rank[p[0].kind] + rank[p[1].kind] - rank[q[0].kind] - rank[q[1].kind]; });
      var cols = Math.ceil(all.length / 8), rows = Math.min(8, all.length), w = cols === 1 ? 220 : cols === 2 ? 180 : 92, gap = (W - cols * w) / (cols + 1);
      all.forEach(function (pair, k) {
        var x = gap + (w + gap) * Math.floor(k / 8), y = 16 + 240 * (k % 8 + 0.5) / rows, faint = v.show === 1 && !both(pair);
        var top = pair[0].up ? pair[0] : pair[1], low = pair[0].up ? pair[1] : pair[0], head = cols > 2 ? 4 : 6;
        if (both(pair)) out += '<rect x="' + (x + w * 0.26).toFixed(1) + '" y="' + (y - 13) + '" width="' + (w * 0.48).toFixed(1) + '" height="26" rx="5" fill="#F5C451" fill-opacity="0.22" stroke="#B45309" stroke-width="1.4"/>';
        out += strand(top, x, y - 3.5, w, faint, head) + strand(low, x, y + 3.5, w, faint, head);
      });
      ["old", "long", "short"].forEach(function (kind, i) {
        var x = [20, 132, 288][i];
        out += '<path fill="none" stroke-width="3" ' + mix("stroke", INK[kind]) + ' d="M' + x + ' 281h24"/>' + text(x + 30, 285, KIND[vi][i], "start");
      });
      return out;
    },
  };
})());
