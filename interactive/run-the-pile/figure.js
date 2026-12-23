/* F5, chapter 1: the pile of lists for three formulas, one step after the other, by the six rules of the text. The still twin is
   figs/F5/f5-01-pile.py. */
chbFigure("run-the-pile", (function () {
  var W = 440, H = 250, LIST = ["Ca(OH)2", "Al2(SO4)3", "((CH3)3Si)2O"], TOP = "#1D4ED8";

  function copy(pile) { return pile.map(function (l) { return l.map(function (e) { return e.slice(); }); }); }
  function add(list, name, n) {
    var old = list.filter(function (e) { return e[0] === name; })[0];
    if (old) old[1] += n; else list.push([name, n]);
  }
  function walk(text) {
    var pile = [[]], out = [{ pile: copy(pile), read: 0, say: "start" }], find = /([A-Z][a-z]?|[()])(\d*)/g, m;
    while ((m = find.exec(text))) {
      var n = m[2] ? +m[2] : 1, say = "symbol";
      if (m[1] === "(") { pile.push([]); say = "open"; find.lastIndex = m.index + 1; } else if (m[1] === ")") {
        var top = pile.pop();
        top.forEach(function (e) { add(pile[pile.length - 1], e[0], n * e[1]); });
        say = "close";
      } else add(pile[pile.length - 1], m[1], n);
      out.push({ pile: copy(pile), read: find.lastIndex, say: say });
    }
    out[out.length - 1].say = "done";
    return out;
  }
  var ALL = LIST.map(walk);
  function state(v) { var a = ALL[v.which - 1]; return a[Math.min(v.step, a.length - 1)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var s = state(v); return { lists: s.pile.length, read: s.read, say: s.say }; },
    draw: function (v, m, t) {
      var text = LIST[v.which - 1], s = state(v), w = 34, x0 = (W - w * text.length) / 2, empty = t.lang === "vi" ? "rỗng" : "empty";
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      text.split("").forEach(function (r, i) {
        var x = x0 + w * i;
        out.push('<rect x="' + x.toFixed(1) + '" y="18" width="' + w + '" height="34" stroke="currentColor" stroke-width="1" fill="' + (i < s.read ? TOP : "none") + '" fill-opacity="0.2"/><text x="' +
          (x + w / 2).toFixed(1) + '" y="41" font-size="17" font-family="monospace" text-anchor="middle" fill="currentColor">' + r + "</text>");
      });
      var a = x0 + w * s.read;
      out.push('<path d="M' + a.toFixed(1) + ' 10V60" stroke-width="3" style="stroke:color-mix(in srgb, ' + TOP + ' 76%, var(--ink, #1a1a1a))"/>');
      out.push('<path d="M100 232H340" stroke="currentColor" stroke-width="1.5"/>');
      s.pile.forEach(function (list, k) {
        var y = 230 - 48 * k, last = k === s.pile.length - 1, hue = last ? TOP : "#6B7280";
        out.push('<path d="M105 ' + (y - 38) + "L142 " + y + "H298L335 " + (y - 38) + 'Z" stroke-width="' + (last ? 2.4 : 1.3) + '" fill="' + hue + '" fill-opacity="0.12" style="stroke:color-mix(in srgb, ' + hue + ' 76%, var(--ink, #1a1a1a))"/>');
        out.push('<text x="220" y="' + (y - 13) + '" font-size="15" text-anchor="middle" fill="currentColor">' +
          (list.length ? list.map(function (e) { return e[0] + " " + e[1]; }).join("&#160;&#160; ") : empty) + "</text>");
      });
      return out.join("");
    },
  };
})());
