/* F6, chapter 10: the strength of a hold. A washing leaves the share h of the colour, and each washing does the same. Left the
   fibre with forty clamps, right the cloth and the curve of what is left. The still picture is f6-10-three-ways-to-hold. */
chbFigure("mordant-lets-hold", (function () {
  var RED = "#B91C3C", METAL = "#B45309", GREY = "#6B7280", N = 40, X0 = 300, Y0 = 232, WX = 10.5, HY = 1.5;
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function share(v, n) { return Math.pow(v.hold / 100, n); }
  return {
    view: "0 0 540 270",
    model: function (v) {
      var left = 100 * share(v, v.wash);
      return { left: left, one: 100 - v.hold, half: Math.log(0.5) / Math.log(v.hold / 100),
        say: v.wash === 0 ? "start" : v.wash <= 1 ? "first" : left >= 80 ? "strong" : left >= 50 ? "paler" : left >= 10 ? "faded" : "gone" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="270"/>'], stay = Math.round(N * m.left / 100), i, n, x, y, on, px, py;
      function text(x, y, words, side, bold) { out.push('<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      function line(x, y, x2, y2, faint) { out.push('<line class="line" style="stroke-width:1"' + (faint ? ' opacity="0.22"' : "") + ' x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '"/>'); }
      text(118, 18, vi ? "40 chiếc kẹp trên sợi" : "40 clamps on the fibre", "middle", true);
      for (i = 0; i < 5; i++) {
        y = 36 + 47 * i;
        out.push('<rect x="10" y="' + y + '" width="216" height="15" rx="4" fill="#C8A874" fill-opacity="0.4" stroke-width="1" ' + ink("stroke", "#8A6D3B") + "/>");
      }
      for (i = 0; i < N; i++) {
        x = 24 + 27 * (i % 8); y = 36 + 47 * Math.floor(i / 8); on = (i * 17) % N < stay;
        out.push('<rect x="' + (x - 5) + '" y="' + (y + 12) + '" width="10" height="9" fill="' + METAL + '" fill-opacity="0.45" stroke-width="1" ' + ink("stroke", METAL) + "/>");
        out.push('<circle cx="' + x + '" cy="' + (y + 27.5) + '" r="6.5" stroke-width="1.2" ' + (on ? 'fill="' + RED + '" fill-opacity="0.85" ' + ink("stroke", RED) : 'fill="none" stroke-dasharray="2 2" opacity="0.55" ' + ink("stroke", GREY)) + "/>");
      }
      text(X0 + 38, 18, vi ? "vải mới" : "new cloth", "middle", true);
      text(X0 + 172, 18, vi ? "bây giờ" : "now", "middle", true);
      [[X0, 1], [X0 + 134, m.left / 100]].forEach(function (p) {
        out.push('<rect x="' + p[0] + '" y="26" width="76" height="34" fill="#fff" stroke-width="1" ' + ink("stroke", GREY) + "/>");
        out.push('<rect x="' + p[0] + '" y="26" width="76" height="34" fill="' + RED + '" fill-opacity="' + t.f2(0.9 * p[1]) + '"/>');
      });
      for (i = 0; i <= 100; i += 25) { line(X0, Y0 - HY * i, X0 + 20 * WX, Y0 - HY * i, i > 0); text(X0 - 9, Y0 - HY * i + 4, String(i), "end"); }
      for (i = 0; i <= 20; i += 5) text(X0 + WX * i, Y0 + 15, String(i), "middle");
      text(X0 + 10 * WX, Y0 + 31, vi ? "số lần giặt; phần trăm màu còn lại" : "washings; percent of the colour left", "middle");
      for (n = 0; n <= 20; n++) {
        px = X0 + WX * n; py = Y0 - HY * 100 * share(v, n);
        out.push('<circle cx="' + t.f2(px) + '" cy="' + t.f2(py) + '" r="' + (n === v.wash ? 5.5 : 2.4) + '" stroke-width="1.2" ' + (n <= v.wash ? 'fill="' + RED + '" ' : 'fill="#fff" ') + ink("stroke", RED) + "/>");
      }
      return out.join("");
    }
  };
})());
