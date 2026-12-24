/* F5, chapter 7: nine turns in a second, read too seldom or often enough; see figure.yaml. */
chbFigure("read-too-seldom", (function () {
  var W = 460, H = 250, X0 = 24, X1 = 436, YM = 74, TALL = 40, Y0 = 214, TRUE = 9, MOST = 20;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  function curve(hex, wide, d, extra) { return '<path fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>'; }
  function px(s) { return X0 + (X1 - X0) * s; }
  function fx(f) { return X0 + (X1 - X0) * f / MOST; }
  function seen(rate) { return TRUE - rate * Math.floor(TRUE / rate + 0.5); } // the wave that the readings show
  function wave(t, f, n) {
    var d = "", k;
    for (k = 0; k <= n; k++) d += (k ? "L" : "M") + t.f2(px(k / n)) + " " + t.f2(YM - TALL * Math.sin(2 * Math.PI * f * k / n));
    return d;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = seen(v.rate);
      var edge = Math.abs(2 * f) === v.rate;
      return { half: v.rate / 2, seen: edge ? 0 : Math.abs(f), say: f === 0 ? "still" : edge ? "edge" : v.rate > 2 * TRUE ? "right" : f < 0 ? "back" : "slow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', blue = "#1D4ED8", grey = "#6B7280", red = "#B45309", k, x, lost = m.say === "edge";
      out += text("num", X0, 18, vi ? "9 vòng trong một giây, và các lần đọc" : "9 turns in a second, and the readings", "start");
      out += line("grid", X0, YM, X1, YM) + curve(grey, 0.9, wave(t, TRUE, 540));
      if (!lost) out += curve(blue, 1.7, wave(t, seen(v.rate), 540));
      for (k = 0; k <= v.rate; k++) out += dot(px(k / v.rate), YM - TALL * Math.sin(2 * Math.PI * TRUE * k / v.rate), 3.6, "#1F2328");
      out += '<rect class="grid" stroke="none" ' + ink("fill", blue) + ' fill-opacity="0.12" x="' + X0 + '" y="156" width="' + t.f2(fx(m.half) - X0) + '" height="' + (Y0 - 156) + '"/>';
      out += line("", fx(m.half), 148, fx(m.half), Y0, ' stroke-dasharray="4 3" stroke-width="1.3" ' + ink("stroke", blue));
      x = fx(m.half);
      out += text("num", x, 143, vi ? "nửa tần số đọc" : "half the rate", x > 390 ? "end" : x < 70 ? "start" : "middle");
      out += line("", fx(TRUE), 170, fx(TRUE), Y0, ' stroke-dasharray="2 3" stroke-width="2" ' + ink("stroke", grey));
      if (!lost) out += line("", fx(m.seen), 170, fx(m.seen), Y0, ' stroke-width="4" ' + ink("stroke", m.say === "right" ? blue : red));
      out += line("axis", X0, Y0, X1, Y0);
      for (k = 0; k <= MOST; k += 5) out += line("tick", fx(k), Y0, fx(k), Y0 + 4) + text("num", fx(k), Y0 + 17, t.num(k, 0));
      return out + text("num", X1, Y0 + 32, vi ? "vòng trong một giây" : "turns in a second", "end");
    },
  };
})());
