/* F6, chapter 11: half of the barium goes at each step. Left 400 metal atoms of the salt, then the needle of the rays and the
   number of the balance, and right the curve of the mean weight. The still picture is f6-11-weights-of-the-salt. */
chbFigure("purify-radium", (function () {
  var BLUE = "#1D4ED8", RED = "#B91C3C", GREY = "#6B7280", BA = 137, RA = 225, X0 = 300, Y0 = 228, WX = 9.6, HY = 1.85, SIDE = 20;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + '"'; }
  function salt(n) { var b = Math.pow(2, 16 - n); return { b: b, x: 1 / (b + 1), m: (BA * b + RA) / (b + 1) }; }
  return {
    view: "0 0 540 280",
    model: function (v) {
      var s = salt(v.step);
      return { ba: s.b, share: 100 * s.x, rays: s.x * 65537, mean: s.m,
        say: v.step === 0 ? "start" : s.m < 138 ? "asleep" : s.m < 174 ? "wakes" : s.m < 220 ? "climbs" : "stops" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="280"/>'], red = Math.round(4 * m.share), i, on, pts = [];
      function text(x, y, words, side, bold) { out.push('<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      function line(x, y, x2, y2, faint) { out.push('<line class="line" style="stroke-width:1"' + (faint ? ' opacity="0.22"' : "") + ' x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '"/>'); }
      text(98, 20, vi ? "400 nguyên tử kim loại" : "400 metal atoms", "middle", true);
      for (i = 0; i < 400; i++) {
        on = (i * 171 + 87) % 400 < red;
        out.push('<circle cx="' + (18 + 8.4 * (i % SIDE)).toFixed(1) + '" cy="' + (36 + 8.4 * Math.floor(i / SIDE)).toFixed(1) + '" r="' + (on ? 3.8 : 2.8) + '" fill="' + (on ? RED : "#9CA3AF") + '" fill-opacity="' + (on ? 1 : 0.5) + '"/>');
      }
      out.push('<circle cx="22" cy="218" r="3.8" fill="' + RED + '"/>'); text(32, 222, "radium", "start");
      out.push('<circle cx="108" cy="218" r="2.8" fill="#9CA3AF"/>'); text(117, 222, vi ? "barium" : "barium", "start");
      // the bar of the rays: each step of two has the same height
      text(222, 20, vi ? "tia" : "rays", "middle", true);
      out.push('<rect x="211" y="32" width="22" height="168" fill="none" stroke-width="1" ' + ink("stroke", GREY) + "/>");
      i = 168 * (Math.log(m.rays) / Math.LN2 + 0.6) / 16.8;
      out.push('<rect x="211" y="' + t.f2(200 - i) + '" width="22" height="' + t.f2(i) + '" fill="' + RED + '" fill-opacity="0.75"/>');
      text(222, 222, "× " + (m.rays < 9.95 ? t.num(m.rays, 0) : (m.rays < 9999.5 ? String(Math.round(m.rays)) : String(Math.round(m.rays)).replace(/\B(?=(\d{3})+(?!\d))/g, vi ? " " : ","))), "middle");
      text(400, 20, vi ? "trọng lượng nguyên tử trung bình" : "mean atomic weight", "middle", true);
      [137, 160, 180, 200, 225].forEach(function (w) { line(X0, Y0 - HY * (w - 130), X0 + 23 * WX, Y0 - HY * (w - 130), true); text(X0 - 6, Y0 - HY * (w - 130) + 4, String(w), "end"); });
      line(X0, Y0, X0 + 23 * WX, Y0); line(X0, Y0, X0, Y0 - HY * 104);
      for (i = 0; i <= 20; i += 5) text(X0 + WX * i, Y0 + 16, String(i), "middle");
      text(X0 + 11 * WX, Y0 + 34, vi ? "số lần bỏ đi một nửa barium" : "times that half the barium went", "middle");
      for (i = 0; i <= 88; i++) pts.push(t.f2(X0 + WX * i / 4) + "," + t.f2(Y0 - HY * (salt(i / 4).m - 130)));
      out.push('<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="1.8" ' + ink("stroke", BLUE) + "/>");
      out.push('<circle cx="' + t.f2(X0 + WX * v.step) + '" cy="' + t.f2(Y0 - HY * (m.mean - 130)) + '" r="5.5" fill="' + BLUE + '"/>');
      return out.join("");
    }
  };
})());
