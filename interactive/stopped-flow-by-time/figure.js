/* O3, chapter 5: a machine for the first milliseconds in five moments. The still picture is figs/O3/o3-05-stopped-flow-machine.py. */
chbFigure("stopped-flow-by-time", (function () {
  var W = 420, H = 210, SINCE = [0, 0, 0, 5, 20], NAME = ["full", "push", "stop", "watch", "late"], MOVED = [0, 0.5, 1, 1, 1];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = v.step - 1, age = i ? 1 + SINCE[i] : 0;
      return { since: SINCE[i], age: age, pairs: 100 * (1 - Math.exp(-0.2 * age)), say: NAME[i] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i = v.step - 1, go = 26 * MOVED[i], vi = t.lang === "vi";
      var A = "#0F6868", B = "#1D4ED8", MIX = "#7C3AED", GREY = "#6B7280";
      function line(x1, y1, x2, y2, ink, w, more) { out.push('<line x1="' + t.f2(x1) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '" stroke="' + ink + '" stroke-width="' + w + '"' + (more || "") + "/>"); }
      function box(x, y, w, h, fill, part, edge) { out.push('<rect x="' + t.f2(x) + '" y="' + t.f2(y) + '" width="' + t.f2(w) + '" height="' + t.f2(h) + '" fill="' + fill + '" fill-opacity="' + t.f2(part) + '" stroke="' + (edge || "none") + '" stroke-width="1.4"/>'); }
      function say(x, y, en, vn, where) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (where || "middle") + '">' + (vi ? vn : en) + "</text>"); }
      function arrow(x1, y1, x2, y2, ink) {
        var n = Math.hypot(x2 - x1, y2 - y1), a = (x2 - x1) / n, b = (y2 - y1) / n;
        line(x1, y1, x2 - 5 * a, y2 - 5 * b, ink, 2);
        out.push('<path d="M' + t.f2(x2) + " " + t.f2(y2) + "L" + t.f2(x2 - 9 * a - 4 * b) + " " + t.f2(y2 - 9 * b + 4 * a) + "L" + t.f2(x2 - 9 * a + 4 * b) + " " + t.f2(y2 - 9 * b - 4 * a) + 'Z" fill="' + ink + '"/>');
      }
      // the plate and the two syringes
      box(10 + go, 50, 7, 110, GREY, 0.35, GREY);
      [[70, A, "A"], [140, B, "B"]].forEach(function (s) {
        line(17 + go, s[0], 62 + go, s[0], GREY, 3);
        box(62 + go, s[0] - 12, 66 - go, 24, s[1], 0.25);
        box(50, s[0] - 12, 78, 24, "none", 1, GREY);
        line(62 + go, s[0] - 12, 62 + go, s[0] + 12, GREY, 4);
        out.push('<path d="M128 ' + s[0] + "L150 " + s[0] + 'L172 105" fill="none" stroke="' + s[1] + '" stroke-opacity="0.45" stroke-width="6"/>');
        say(109, s[0] + 5, s[2], s[2]);
      });
      // the channel, the cell and the third syringe; the shade is the part of the pairs
      var shade = i ? 0.12 + 0.55 * m.pairs / 100 : 0;
      box(172, 100, 150, 10, MIX, i ? 0.12 : 0, GREY);
      box(232, 92, 30, 26, MIX, shade, GREY);
      out.push('<circle cx="174" cy="105" r="10" fill="' + MIX + '" fill-opacity="' + (i ? 0.2 : 0) + '" stroke="' + GREY + '" stroke-width="1.4"/>');
      box(322, 93, 60, 24, "none", 1, GREY);
      var end = 330 + 36 * MOVED[i];
      box(322, 93, end - 322, 24, MIX, i ? 0.12 : 0);
      line(end, 93, end, 117, GREY, 4);
      line(end, 105, end + 34, 105, GREY, 3);
      box(401, 82, 7, 46, GREY, 0.35, GREY);
      // the light
      out.push('<circle cx="247" cy="48" r="6" fill="#F59E0B" fill-opacity="0.5" stroke="#B45309" stroke-width="1.4"/>');
      arrow(247, 56, 247, 148, "#B45309");
      box(234, 149, 26, 11, GREY, 0.35, GREY);
      say(247, 34, "lamp", "đèn"); say(247, 176, "light meter", "máy đo ánh sáng");
      say(202, 86, "mixer", "bộ trộn"); say(89, 48, "two syringes", "hai ống tiêm"); say(404, 72, "stop", "chốt chặn", "end");
      if (i === 1) { arrow(24, 184, 64, 184, "#B91C1C"); say(70, 189, "push", "đẩy", "start"); arrow(274, 130, 310, 130, "#B91C1C"); }
      if (i > 1) say(330, 150, t.num(m.since, 0) + " ms", t.num(m.since, 0) + " ms");
      return out.join("");
    },
  };
})());
