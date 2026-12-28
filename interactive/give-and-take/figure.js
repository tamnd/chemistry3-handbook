/* I3, chapter 3: a metal and carbon monoxide, step by step: the giving, the taking, and both at once. See figure.yaml. */
chbFigure("give-and-take", (function () {
  var W = 480, H = 300, BLUE = "#1D4ED8", GREY = "#64748B", INK = "#1F2328", Y = 150;
  var SAY = ["start", "gives", "meets", "takes", "both"], FLOWS = [0, 1, 1, 2, 2];
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { flows: FLOWS[v.step], say: SAY[v.step] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = v.step, f = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var x0 = s === 0 ? 100 : 130, x1 = s === 0 ? 300 : 270, x2 = x1 + (s > 2 ? 104 : 94);
      function lobe(x, way, long, wide, plus, hue, full, mark) {
        var a = way * Math.PI / 180, up = [], down = [], i, u, w, k;
        for (i = 0; i <= 24; i += 1) {
          k = Math.PI * i / 24; u = long * (1 - Math.cos(k)) / 2; w = wide / 2 * Math.sin(k) * (0.55 + 0.45 * u / long);
          up.push(f(x + u * Math.cos(a) - w * Math.sin(a)) + " " + f(Y - u * Math.sin(a) - w * Math.cos(a)));
          down.unshift(f(x + u * Math.cos(a) + w * Math.sin(a)) + " " + f(Y - u * Math.sin(a) + w * Math.cos(a)));
        }
        out.push('<path d="M' + up.concat(down).join("L") + 'Z" style="fill:' + hue + ";fill-opacity:" + (full ? (plus ? 0.55 : 0.2) : 0.03) + ";stroke:" + hue + ";stroke-width:1.6" + (full ? "" : ";stroke-dasharray:4 3") + '"/>');
        out.push(word(f(x + mark * long * Math.cos(a)), f(Y - mark * long * Math.sin(a) + 5), plus ? "+" : "\u2212"));
      }
      function dot(x, y) { out.push('<circle cx="' + f(x) + '" cy="' + f(y) + '" r="4" style="fill:' + INK + ';stroke:#FFFFFF;stroke-width:1"/>'); }
      function arrow(xa, xb, y, lift, hue, wide) {                // a bent arrow from xa to xb
        var d = xb > xa ? 1 : -1;
        out.push('<path d="M' + xa + " " + y + "Q" + (xa + xb) / 2 + " " + (y - lift) + " " + (xb - 6 * d) + " " + (y - (lift > 0 ? 4 : -4)) + '" style="fill:none;stroke:' + hue + ";stroke-width:" + wide + '"/>');
        out.push('<path d="M' + xb + " " + (y + (lift > 0 ? 3 : -3)) + "l" + (-14 * d) + " " + (lift > 0 ? -12 : 12) + "l" + (-1 * d) + " " + (lift > 0 ? 14 : -14) + 'z" style="fill:' + hue + '"/>');
      }
      function stick(a, b, n, w) { for (var k = 0; k < n; k += 1) out.push('<line x1="' + a + '" x2="' + b + '" y1="' + f(Y + 6 * (k - (n - 1) / 2)) + '" y2="' + f(Y + 6 * (k - (n - 1) / 2)) + '" style="stroke:' + GREY + ";stroke-width:" + w + '"/>'); }
      function ball(x, r, fill, edge, sign) {
        out.push('<circle cx="' + x + '" cy="' + Y + '" r="' + r + '" style="fill:' + fill + ";stroke:" + edge + ';stroke-width:1.6"/><text x="' + x + '" y="' + (Y + 5) + '" text-anchor="middle" style="font-size:14px;fill:' + INK + '">' + sign + "</text>");
      }
      if (s > 0) stick(x0, x1, s === 4 ? 2 : 1, s > 2 ? 4 : 2.5);
      stick(x1, x2, s > 2 ? 2 : 3, 2);
      if (s < 2) {
        lobe(x0, 180, 56, 40, true, GREY, false, 0.7);
        lobe(x0, 0, 78, 52, true, GREY, s === 1, 0.6);
        lobe(x1, 180, 82, 52, true, BLUE, true, 0.38);
        dot(x1 - (s ? 66 : 58), Y - 7); dot(x1 - (s ? 66 : 58), Y + 7);
        out.push(word(x0 + 40, Y + 58, s ? (vi ? "được chia sẻ" : "shared") : (vi ? "chỗ trống" : "empty place")), word(x1 - 36, Y - 44, vi ? "cặp electron" : "the pair"));
      } else {
        lobe(x0, 45, 84, 48, true, GREY, true, 0.52); lobe(x0, 135, 84, 48, false, GREY, true, 0.55); lobe(x0, 225, 84, 48, true, GREY, true, 0.55); lobe(x0, 315, 84, 48, false, GREY, true, 0.52);
        lobe(x1, 105, 78, 42, true, BLUE, s > 2, 0.62); lobe(x1, -105, 78, 42, false, BLUE, s > 2, 0.62);
        lobe(x2, 75, 54, 30, false, BLUE, s > 2, 0.62); lobe(x2, -75, 54, 30, true, BLUE, s > 2, 0.62);
        if (s < 4) { [1, -1].forEach(function (k) { dot(x0 + (s === 2 ? 48 : 60), Y - k * (s === 2 ? 48 : 58)); }); }
        out.push(word(x0 - 60, Y - 78, vi ? "đám mây d, đầy" : "d cloud, full"), word(x2 + 20, Y - 66, s === 2 ? (vi ? "trống" : "empty") : (vi ? "được chia sẻ" : "shared"), "start"));
      }
      if (s === 1) arrow(x1 - 30, x0 + 34, 88, 30, BLUE, 3);
      if (s > 2) { arrow(x0 + 50, x1 - 22, 72, 26, GREY, 4); arrow(x0 + 50, x1 - 22, 228, -26, GREY, 4); }
      if (s === 4) out.push('<path d="M' + (x1 - 20) + " " + Y + "L" + (x0 + 36) + " " + Y + '" style="stroke:' + BLUE + ';stroke-width:4"/><path d="M' + (x0 + 26) + " " + Y + 'l14 -7v14z" style="fill:' + BLUE + '"/>');
      ball(x0, 23, "#CBD5E1", "#334155", "M"); ball(x1, 14, "#C3CBD5", GREY, "C"); ball(x2, 15, "#EFBFA8", "#C2410C", "O");
      out.push(word(W / 2, 30, (vi ? ["trước khi gặp", "CO cho", "dấu khớp với dấu", "CO nhận", "cả hai cùng lúc"] : ["before they meet", "CO gives", "sign meets sign", "CO takes", "both at once"])[s], "middle", "font-weight:700"));
      if (s > 0) out.push(word((x0 + x1) / 2, 284, s > 2 ? (vi ? "mạnh hơn" : "stronger") : (vi ? "liên kết" : "a bond")), word((x1 + x2) / 2 + 6, 284, s > 2 ? (vi ? "yếu hơn" : "weaker") : (vi ? "như cũ" : "as before")));
      return out.join("");
    },
  };
})());
