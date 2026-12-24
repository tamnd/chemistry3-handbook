/* A2, chapter 8: the comb of a group with zero to six equal neighbours; see figure.yaml. */
chbFigure("coin-builder", (function () {
  var W = 440, H = 270, X0 = 24, X1 = 416, Y0 = 220, TOP = 140, J = 7, MOST = 27;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function px(f) { return X0 + (X1 - X0) * (MOST - f) / (2 * MOST); }               // the larger frequency stands on the left
  function row(n) { for (var out = [1], k = 0; k < n; k++) out.push(out[k] * (n - k) / (k + 1)); return out; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.neighbours, r = row(n), most = Math.max.apply(null, r);
      return { row: r, lines: n + 1, width: n * J, outer: 100 / most, say: n === 0 ? "silent" : n < 4 ? "clear" : n < 6 ? "low" : "lost" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.neighbours, all = Math.pow(2, n), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, f, y, x, up, pts = "";
      out += '<circle fill="none" stroke-width="3" ' + ink("stroke", "#1D4ED8") + ' cx="44" cy="30" r="13"/>' + text("lab", 44, 60, vi ? "ta" : "us");
      for (k = 0; k < n; k++) {
        x = 100 + 44 * k; up = k % 2 === 0;
        out += '<circle fill-opacity="0.18" stroke-width="1.6" ' + ink("fill", up ? "#6D28D9" : "#4D7C0F") + ' cx="' + x + '" cy="30" r="13"/>';
        out += '<path fill="none" stroke-width="2" ' + ink("stroke", up ? "#6D28D9" : "#4D7C0F") + ' d="M' + x + (up ? " 38V23M" + (x - 5) + " 28L" + x + " 22L" + (x + 5) + " 28" : " 22V37M" + (x - 5) + " 32L" + x + " 38L" + (x + 5) + " 32") + '"/>';
      }
      if (n) out += text("lab", 100 + 22 * (n - 1), 60, vi ? "láng giềng" : (n === 1 ? "neighbour" : "neighbours"));
      out += line("axis", X0, Y0, X1, Y0);
      for (f = -20; f <= 20; f += 10) out += line("tick", px(f), Y0, px(f), Y0 + 4) + text("num", px(f), Y0 + 18, (f < 0 ? "−" : "") + t.num(Math.abs(f), 0));
      for (i = 0; i <= 1080; i++) {
        f = MOST - i / 20; y = 0;
        for (k = 0; k <= n; k++) y += m.row[k] / all * 0.25 / (Math.pow(f - (n / 2 - k) * J, 2) + 0.25);      // each line is 1 Hz wide at half its height
        pts += (i ? "L" : "M") + t.f2(px(f)) + " " + t.f2(Y0 - TOP * y);
      }
      out += '<path fill="none" stroke-width="1.8" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>';
      for (k = 0; k <= n; k++) out += text("num", px((n / 2 - k) * J), Y0 - TOP * m.row[k] / all - 6, String(m.row[k]));
      return out + text("num", (X0 + X1) / 2, H - 8, vi ? "khoảng cách đến chính giữa, Hz" : "distance from the middle, Hz");
    },
  };
})());
