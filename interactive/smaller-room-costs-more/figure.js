/* P1, chapter 6: the levels of an electron in a room between two walls; see figure.yaml. The still picture is
   figs/P1/p1-06-smaller-room-costs-more.py. */
chbFigure("smaller-room-costs-more", (function () {
  var W = 400, H = 260, FLOOR = 226, TOP = 14, MOST = 14, CX = 214, WAVE = "#0F6868", JUMP = "#1D4ED8";
  var ONE = 0.37603016, HC = 1239.84198;              // eV for the lowest level in a room of 1 nm, and eV nm

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = ONE / (v.l * v.l), w = HC / (3 * e);
      return { first: e, jump: 3 * e, wave: w, say: w < 380 ? "short" : w > 750 ? "long" : "seen" };
    },
    draw: function (v, m, t) {
      var out = [], half = 72 * v.l, a = CX - half, b = CX + half, k = (FLOOR - TOP) / MOST, j, e, y, i, p, amp, y1, y2;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (e = 0; e <= MOST; e += 2) {
        y = FLOOR - k * e;
        out.push('<line class="axis" x1="34" y1="' + t.f2(y) + '" x2="39" y2="' + t.f2(y) + '"/>' + text("num", 30, t.f2(y + 4), e, "end"));
      }
      out.push('<line class="axis" x1="39" y1="' + FLOOR + '" x2="39" y2="' + TOP + '"/>' + text("lab", 46, TOP + 8, "eV", "start"));
      out.push('<line stroke="currentColor" stroke-opacity="0.4" stroke-dasharray="4 3" x1="' + t.f2(a) + '" y1="' + FLOOR + '" x2="' + t.f2(b) + '" y2="' + FLOOR + '"/>');
      for (j = 1; j * j * m.first <= MOST && j < 30; j++) {
        y = FLOOR - k * j * j * m.first;
        out.push('<line ' + ink("stroke", WAVE) + ' stroke-width="' + (j < 3 ? 2 : 0.9) + '" x1="' + t.f2(a) + '" y1="' + t.f2(y) + '" x2="' + t.f2(b) + '" y2="' + t.f2(y) + '"/>');
      }
      y1 = FLOOR - k * m.first;
      amp = Math.min(16, 2 + 0.5 * k * m.jump);
      for (i = 0, p = []; i <= 60; i++) p.push((i ? "L" : "M") + t.f2(a + (b - a) * i / 60) + " " + t.f2(y1 - amp * Math.sin(Math.PI * i / 60)));
      if (y1 > TOP) out.push('<path fill="' + WAVE + '" fill-opacity="0.18" ' + ink("stroke", WAVE) + ' stroke-width="1.2" d="' + p.join("") + '"/>');
      y2 = FLOOR - k * (m.first + m.jump);
      if (y1 > TOP && y1 - Math.max(y2, TOP) > 8) {
        i = a + 0.8 * (b - a);
        out.push('<line ' + ink("stroke", JUMP) + ' stroke-width="2" x1="' + t.f2(i) + '" y1="' + t.f2(y1) + '" x2="' + t.f2(i) + '" y2="' + t.f2(Math.max(y2 + 6, TOP)) + '"/>');
        if (y2 >= TOP) out.push('<path ' + ink("fill", JUMP) + ' d="M' + t.f2(i) + " " + t.f2(y2) + 'l4 8h-8Z"/>');
      }
      [a, b].forEach(function (x) {
        out.push('<line stroke="currentColor" stroke-width="3" x1="' + t.f2(x) + '" y1="' + FLOOR + '" x2="' + t.f2(x) + '" y2="' + (TOP - 6) + '"/>');
      });
      out.push(text("lab", CX, 246, t.num(v.l, 2) + " nm"));
      return out.join("");
    },
  };
})());
