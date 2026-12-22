/* F2, chapter 5: eight steps, and one of them goes wrong. The bar shows how far the concentration is from the one that was wanted. */
chbFigure("solution-in-eight-steps", (function () {
  var W = 440, H = 270, C = 2.19 / 58.44 / 0.1, WATER = "#A3BED5", LINE = "#3E78A8", MARK = "#B3472F", GOOD = "#0F6868";
  var EN = ["weigh", "dissolve", "wait", "pour", "rinse", "fill", "drop by drop", "turn it ten times"];
  var VI = ["cân", "hoà tan", "chờ", "rót", "tráng", "đổ nước", "nhỏ giọt", "lật mười lần"];

  function high(mm) { var ml = Math.PI * 0.36 * mm / 10; return 100 * (100 / (100 + ml) - 1); }
  var WRONG = [0, -100 * 0.1 / 2.19, -100 * 0.05 / 2.19, 100 * (0.99820 / 0.99565 - 1), -2, -1, high(10), high(3), -100];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { wrong: WRONG[v.skip], conc: C * (1 + WRONG[v.skip] / 100), say: "s" + v.skip };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", names = vi ? VI : EN, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, x, bad, s;
      function X(p) { return 330 + 18 * p; }
      for (k = 0; k < 8; k++) {
        y = 26 + 27 * k;
        bad = v.skip === k + 1;
        out.push('<circle cx="18" cy="' + y + '" r="10" fill="' + (bad ? MARK : GOOD) + '"/>');
        out.push('<path d="' + (bad ? "M14 " + (y - 4) + "L22 " + (y + 4) + "M22 " + (y - 4) + "L14 " + (y + 4) : "M13 " + y + "L17 " + (y + 4) + "L23 " + (y - 4)) + '" fill="none" stroke="#ffffff" stroke-width="2.2"/>');
        out.push('<text class="lab" x="36" y="' + (y + 5) + '"' + (bad ? ' font-weight="bold"' : "") + ">" + names[k] + "</text>");
      }
      /* the flask; without the turns the salt lies at the floor */
      if (v.skip === 8) out.push('<path d="M157 214A34 34 0 1 1 199 214Z" fill="#E4ECF3"/><path d="M157 214A34 34 0 0 1 146 178H210A34 34 0 0 1 199 214Z" fill="' + LINE + '" fill-opacity="0.7"/>');
      else out.push('<path d="M157 214A34 34 0 1 1 199 214Z" fill="' + WATER + '"/>');
      s = v.skip === 6 ? 14 : v.skip === 7 ? 6 : v.skip === 3 ? -5 : 0;
      out.push('<rect x="170" y="' + (118 - s) + '" width="16" height="' + (42 + s) + '" fill="' + (v.skip === 8 ? "#E4ECF3" : WATER) + '"/><line x1="170" y1="' + (118 - s) + '" x2="186" y2="' + (118 - s) + '" stroke="' + LINE + '" stroke-width="1.6"/>');
      out.push('<path d="M170 76V156A34 34 0 0 0 157 214H199A34 34 0 0 0 186 156V76" fill="none" stroke="#1a1a1a" stroke-width="1.8"/><line x1="162" y1="118" x2="194" y2="118" stroke="#1a1a1a" stroke-width="2.2"/>');
      /* the bar of the error */
      out.push('<text class="lab" x="330" y="62" text-anchor="middle">' + (vi ? "nồng độ sai lệch, %" : "concentration wrong by, %") + "</text>");
      for (k = -5; k <= 5; k += 1) out.push('<line class="grid" x1="' + X(k) + '" y1="86" x2="' + X(k) + '" y2="150"/>');
      for (k = -4; k <= 4; k += 2) out.push('<text class="num" x="' + X(k) + '" y="168" text-anchor="middle">' + (k > 0 ? "+" + k : k < 0 ? "−" + -k : "0") + "</text>");
      x = Math.max(-5, m.wrong);
      out.push('<rect x="' + t.f2(Math.min(X(0), X(x))) + '" y="102" width="' + t.f2(Math.abs(X(x) - X(0))) + '" height="32" fill="' + MARK + '"/>');
      if (m.wrong < -5) out.push('<path d="M' + X(-5) + " 96L" + (X(-5) - 13) + " 118L" + X(-5) + ' 140Z" fill="' + MARK + '"/>');
      out.push('<line class="axis" x1="' + X(0) + '" y1="80" x2="' + X(0) + '" y2="154"/>');
      if (v.skip === 8) out.push('<text class="tick" x="330" y="196" text-anchor="middle">' + (vi ? "một mẫu lấy ở cổ bình" : "a sample from the neck") + "</text>");
      return out.join("");
    },
  };
})());
