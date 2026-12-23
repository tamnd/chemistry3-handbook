/* F5, chapter 3: a packed line of a spectrum, one piece after the other, by the table of the text. The still twin is
   figs/F5/f5-03-packed.py. */
chbFigure("unpack-by-hand", (function () {
  var W = 440, H = 250, BLUE = "#1D4ED8", LINES = ["A02K5J2%j1TL", "AJT%jX", "@VKT%TLkj%J"];
  var VALUE = "@ABCDEFGHI", VALUE_NEG = " abcdefghi", STEP = "%JKLMNOPQR", STEP_NEG = " jklmnopqr", COUNT = " STUVWXYZs";

  function lead(sign, rest, plus, minus) {
    var p = plus.indexOf(sign), n = minus.indexOf(sign);
    return p >= 0 ? +(p + rest) : n >= 0 ? -(n + rest) : null;
  }
  function walk(text) {
    var out = [], values = [], step = 0, at = 0;
    text.match(/\D\d*/g).forEach(function (piece) {
      var sign = piece[0], rest = piece.slice(1), kind = "value", n = lead(sign, rest, VALUE, VALUE_NEG), last = values[values.length - 1];
      if (n !== null) values.push(n);
      else if ((n = lead(sign, rest, STEP, STEP_NEG)) !== null) { kind = "step"; step = n; values.push(last + step); } else {
        kind = "count";
        for (var k = 1; k < +(COUNT.indexOf(sign) + rest); k++) values.push(last + k * step);
      }
      at += piece.length;
      out.push({ values: values.slice(), read: at, from: at - piece.length, kind: kind });
    });
    out[out.length - 1].kind = "done";
    return out;
  }
  var ALL = LINES.map(walk);
  function state(v) { var a = ALL[v.line - 1]; return a[Math.min(v.step, a.length) - 1]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var s = state(v); return { value: s.values[s.values.length - 1], count: s.values.length, say: s.kind }; },
    draw: function (v, m, t) {
      var text = LINES[v.line - 1], s = state(v), all = ALL[v.line - 1], full = all[all.length - 1].values, w = 30, x0 = (W - w * text.length) / 2;
      var low = Math.min.apply(null, full), high = Math.max.apply(null, full), gap = Math.min(52, 390 / full.length), left = (W - gap * (full.length - 1)) / 2;
      function x(k) { return left + gap * k; }
      function y(q) { return 192 - 88 * (q - low) / (high - low); }
      function blue(what) { return 'style="' + what + ":color-mix(in srgb, " + BLUE + ' 76%, var(--ink, #1a1a1a))"'; }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      text.split("").forEach(function (r, i) {
        var a = x0 + w * i, now = i >= s.from && i < s.read;
        out.push('<rect x="' + a.toFixed(1) + '" y="18" width="' + w + '" height="34" stroke="currentColor" stroke-width="1" fill="' + (i < s.read ? BLUE : "none") + '" fill-opacity="' + (now ? 0.4 : 0.15) + '"/><text x="' +
          (a + w / 2).toFixed(1) + '" y="41" font-size="17" font-family="monospace" text-anchor="middle" fill="currentColor">' + r + "</text>");
      });
      all.forEach(function (p) { out.push('<path d="M' + (x0 + w * p.from).toFixed(1) + ' 14V56" stroke="currentColor" stroke-width="2"/>'); });
      out.push('<path d="M' + (x0 + w * s.read).toFixed(1) + ' 9V61" stroke-width="3.5" ' + blue("stroke") + "/>");
      out.push('<path d="' + s.values.map(function (q, k) { return (k ? "L" : "M") + x(k).toFixed(1) + " " + y(q).toFixed(1); }).join("") + '" fill="none" stroke-width="1.5" ' + blue("stroke") + "/>");
      full.forEach(function (q, k) {
        if (k < s.values.length) {
          out.push('<circle cx="' + x(k).toFixed(1) + '" cy="' + y(q).toFixed(1) + '" r="4.5" fill="currentColor"/><text x="' + (k ? x(k) : x(k) - 9).toFixed(1) + '" y="' + (y(q) + (k ? -11 : 4)).toFixed(1) +
            '" font-size="13" text-anchor="' + (k ? "middle" : "end") + '" fill="currentColor">' + String(q).replace("-", "\u2212") + "</text>");
        } else out.push('<text x="' + x(k).toFixed(1) + '" y="206" font-size="15" text-anchor="middle" fill="currentColor">?</text>');
        out.push('<text x="' + x(k).toFixed(1) + '" y="228" font-size="12" text-anchor="middle" fill="currentColor">' + (k + 1) + "</text>");
      });
      out.push('<path d="M20 213H420" stroke="currentColor" stroke-width="1"/><text x="220" y="245" font-size="12" text-anchor="middle" fill="currentColor">' +
        (t.lang === "vi" ? "thứ tự của số đo" : "number of the reading") + "</text>");
      return out.join("");
    },
  };
})());
