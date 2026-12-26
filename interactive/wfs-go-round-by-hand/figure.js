/* T1, chapter 11: the reader sets the guess and goes round the ammonia loop, one round at a time; see figure.yaml. */
chbFigure("wfs-go-round-by-hand", (function () {
  var W = 480, H = 300, BACK = "#6D28D9", BLUE = "#1F5FBF", OUT = "#8F5B00", RED = "#D9480F", GREEN = "#0F766E", Y = 92;
  function walk(first, n) {
    var r = [first * 0.9], a = [first * 0.1], k;
    for (k = 0; k < n; k++) { r.push(0.78 * (99 + r[k])); a.push(0.975 * (1 + a[k])); }
    return { r: r, a: a };
  }
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  function go(d, colour) { return '<path d="' + d + '" fill="none" stroke-width="1.8" ' + (colour ? 'stroke="' + colour + '"' : 'class="axis"') + "/>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.round), w = walk(v.first, n), r = w.r[n], a = w.a[n], dr = n ? r - w.r[n - 1] : 0, da = n ? a - w.a[n - 1] : 0;
      return { react: r, argon: a, change: n ? dr : null, changeA: n ? da : null, left: 351 - r, leftA: 39 - a,
        say: !n ? "guess" : Math.abs(351 - r) < 3.51 ? (Math.abs(39 - a) < 0.39 ? "end" : "half") : n < 4 ? "first" : "on" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.round), w = walk(v.first, n), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, y;
      function f(x, d) { var a = x.toFixed(d); return vi ? a.replace(".", ",") : a; }
      function pair(x, y0, r, a) { return text(x, y0, f(r, 1), "middle", ";fill:" + BLUE) + text(x, y0 + 15, f(a, 2), "middle", ";fill:" + OUT); }
      /* the loop with its cut; the numbers are those of the round that comes next */
      var r = w.r[n], a = w.a[n];
      out += go("M6 92H77M91 92H150M206 92H262M318 92H377M70 88L77 92L70 96M143 88L150 92L143 96M255 88L262 92L255 96M370 88L377 92L370 96");
      out += go("M391 92H456M456 85V99", OUT) + go("M290 110V136M286 129L290 136L294 129", GREEN);
      out += go("M384 85V36H284M291 32L284 36L291 40", BACK) + go("M186 36H84V85M80 78L84 85L88 78", BACK) + go("M225 26L240 46M240 26L225 46", RED);
      out += '<rect class="axis" x="150" y="74" width="56" height="36"/><rect class="axis" x="262" y="74" width="56" height="36"/>' + text(178, 96, vi ? "p.ứng" : "react") + text(290, 96, vi ? "tách" : "part");
      out += '<circle class="axis" cx="84" cy="92" r="7"/><circle class="axis" cx="384" cy="92" r="7"/>' + text(84, 116, vi ? "trộn" : "mix") + text(384, 116, vi ? "chia" : "split");
      out += pair(36, 64, 99, 1) + pair(120, 64, 99 + r, 1 + a) + pair(350, 64, 0.8 * (99 + r), 1 + a);
      out += text(135, 14, (n ? (vi ? "vòng " : "round ") + n : (vi ? "bạn đoán" : "your guess")), "middle", ";fill:" + BACK) + text(135, 30, f(r, 1) + " + " + f(a, 2));
      out += text(334, 14, vi ? "nhà máy trả lại" : "the plant sends back", "middle", ";fill:" + BACK) + text(334, 30, f(0.78 * (99 + r), 1) + " + " + f(0.975 * (1 + a), 2));
      out += text(424, 84, "1/40", "middle", ";fill:" + OUT) + text(300, 140, f(0.1 * (99 + r), 1) + (vi ? " mol ammonia" : " mol ammonia"), "start", ";fill:" + GREEN);
      /* the last rows of the table */
      var from = Math.max(0, n - 5), cols = [40, 130, 215, 320, 420];
      [vi ? "vòng" : "round", vi ? "chất p.ứng" : "reactants", vi ? "đổi" : "change", "argon", vi ? "đổi" : "change"].forEach(function (s, i) { out += text(cols[i], 168, s, "middle", i ? ";fill:" + (i < 3 ? BLUE : OUT) : ""); });
      out += '<line class="axis" x1="10" x2="470" y1="174" y2="174"/>';
      for (k = from; k <= n; k++) {
        y = 191 + 17 * (k - from);
        if (k === n) out += '<rect x="10" y="' + (y - 13) + '" width="460" height="17" fill="' + BACK + '" fill-opacity="0.14"/>';
        out += text(cols[0], y, k ? String(k) : (vi ? "đoán" : "guess")) + text(cols[1], y, f(w.r[k], 2)) + text(cols[3], y, f(w.a[k], 2));
        if (k) out += text(cols[2], y, t.num(w.r[k] - w.r[k - 1], 2), "middle", ";fill:" + BLUE) + text(cols[4], y, t.num(w.a[k] - w.a[k - 1], 2), "middle", ";fill:" + OUT);
      }
      return out + text(240, 296, vi ? "mol; xanh: nitơ và hydrogen, vàng đất: argon" : "mol; blue: nitrogen and hydrogen, ochre: argon");
    },
  };
})());
