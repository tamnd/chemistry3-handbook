/* M1, chapter 11: three flat chains turn round their long axis; see figure.yaml. */
chbFigure("three-chains-turn", (function () {
  var W = 460, H = 300, UP = "#1D4ED8", DOWN = "#B45309", GRAY = "#4B5563", STEP = 1.277, RISE = 0.861, SCALE = 18;
  var HALF = 54.75 * Math.PI / 180, OUT = 1.54 * Math.cos(HALF), SIDE = 1.54 * Math.sin(HALF);
  var WORDS = ["uuuuuu", "ududud", "uduudd"];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, extra) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function turn(p, a) { return [p[0], p[1] * Math.cos(a) - p[2] * Math.sin(a), p[1] * Math.sin(a) + p[2] * Math.cos(a)]; }
  function atoms(word) {
    var n = 2 * word.length + 1, out = [], k, c;
    for (k = 0; k < n; k++) out.push({ kind: "c", p: [(k - (n - 1) / 2) * STEP, RISE * (k % 2 - 0.5), 0] });
    for (k = 0; k < word.length; k++) { c = out[2 * k + 1].p; out.push({ kind: word[k], p: [c[0], c[1] + OUT, word[k] === "u" ? SIDE : -SIDE] }); }
    return out;
  }
  function front(word, a) {
    var k, n = 0;
    for (k = 0; k < word.length; k++) if (OUT * Math.sin(a) + (word[k] === "u" ? SIDE : -SIDE) * Math.cos(a) > 0) n++;
    return n;
  }
  function chain(word, a, y0) {
    var list = atoms(word), n = 2 * word.length + 1, k, todo = [], x0 = 290, svg = "";
    var q = list.map(function (e) { var p = turn(e.p, a); return [x0 + SCALE * p[0], y0 - SCALE * p[1], p[2]]; });
    function bond(i, j) {
      todo.push([(q[i][2] + q[j][2]) / 2 - 0.05, line(q[i][0], q[i][1], q[j][0], q[j][1], ' stroke="var(--paper, #fff)" stroke-width="5"') + line(q[i][0], q[i][1], q[j][0], q[j][1], ' stroke-width="2.6" ' + ink("stroke", GRAY))]);
    }
    for (k = 1; k < n; k++) bond(k - 1, k);
    for (k = 0; k < word.length; k++) bond(2 * k + 1, n + k);
    list.forEach(function (e, i) {
      var at = ' cx="' + q[i][0].toFixed(1) + '" cy="' + q[i][1].toFixed(1) + '"', s;
      if (e.kind === "c") s = "<circle" + at + ' r="5.5" ' + ink("fill", GRAY) + "/>";
      else if (e.kind === "u") s = "<circle" + at + ' r="10" stroke="var(--paper, #fff)" stroke-width="1" ' + ink("fill", UP) + "/>";
      else s = "<circle" + at + ' r="9.2" fill="var(--paper, #fff)" stroke-width="2" ' + ink("stroke", DOWN) + "/><circle" + at + ' r="3.2" ' + ink("fill", DOWN) + "/>";
      todo.push([q[i][2], s]);
    });
    todo.sort(function (s, t) { return s[0] - t[0]; }).forEach(function (s) { svg += s[1]; });
    return svg;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.turn * Math.PI / 180, n = WORDS.map(function (w) { return front(w, a); });
      return { iso: n[0], syn: n[1], ata: n[2], say: v.turn % 180 === 0 ? "flat" : n[1] === 6 ? "front" : n[1] === 0 ? "back" : "turned" };
    },
    draw: function (v) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = v.turn * Math.PI / 180;
      ["isotactic", "syndiotactic", "atactic"].forEach(function (name, k) { out += text(14, 57 + 93 * k, name, "start") + chain(WORDS[k], a, 53 + 93 * k); });
      return out;
    },
  };
})());
