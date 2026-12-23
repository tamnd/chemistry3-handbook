/* P4, chapter 8: a pass of a fixed height whose width the reader sets; see figure.yaml. */
chbFigure("narrow-the-pass", (function () {
  var W = 460, H = 220, R = 8.314462618;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { hour: 6 * v.w, times: v.w / 10, ds: R * Math.log(v.w / 10), say: v.w === 10 ? "same" : v.w < 10 ? "tight" : "loose" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", mid = 150, g = 3 * v.w, top = 130, n = Math.max(1, Math.round(v.w / 5)), i, x, d;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      d = [[4, 66], [14, 44], [22, 60], [mid - g - 6, 80], [mid - g, top], [mid + g, top], [mid + g + 6, 80], [280, 56], [288, 40], [298, 62], [298, 206], [4, 206]];
      out.push('<path fill="#8A6D3B" fill-opacity="0.22" d="M' + d.join("L") + 'Z"/><path fill="none" stroke-width="1.8" ' + ink("stroke", "#8A6D3B") + ' d="M' + d.slice(0, 10).join("L") + '"/>');
      for (i = 0; i < n; i++) {
        x = mid + (i - (n - 1) / 2) * Math.min(24, 2 * g / n);
        out.push('<g fill="none" stroke-width="1.7" stroke-linecap="round" ' + ink("stroke", "#86198F") + '><circle r="3.6" cx="' + t.f2(x) + '" cy="' + (top - 26) + '"/><path d="M' + t.f2(x) + " " + (top - 22) + "v11m0,0l-4,11m4,-11l4,11m-4,-19l5,6m-5,-6l-5,6" + '"/></g>');
      }
      out.push(line("", mid - g, top + 14, mid + g, top + 14, ' stroke-width="1.6" ' + ink("stroke", "#86198F")), text("lab", mid, top + 32, v.w + " m"));
      out.push(line("", 24, top, 24, 206, ' stroke-width="1.2" ' + ink("stroke", "#334155")), text("num", 32, 188, vi ? "độ cao không đổi" : "the height stays", "start"));
      out.push('<g ' + ink("fill", "#0F6868") + '><rect fill-opacity="0.5" x="330" y="' + t.f2(196 - 0.58 * m.hour) + '" width="34" height="' + t.f2(0.58 * m.hour) + '"/></g>', line("axis", 320, 196, 450, 196));
      out.push(text("lab", 372, 190, t.num(m.hour, 0), "start"), text("num", 372, 206 + 6, vi ? "người mỗi giờ" : "per hour", "start"));
      out.push(text("num", 320, 22, vi ? "so với 10 m" : "against 10 m", "start"), text("lab", 320, 40, 'Δ<tspan class="it">S</tspan><tspan dy="-5" font-size="9">‡</tspan><tspan dy="5" dx="4">' + (m.ds > 0 ? "+" : "") + t.num(m.ds, 1) + " J/(K mol)</tspan>", "start"));
      return out.join("");
    },
  };
})());
