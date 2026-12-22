/* F2, chapter 12: the repair of a wrong number, step by step, and what a reader asks a year later; see figure.yaml. */
chbFigure("strike-do-not-erase", (function () {
  var W = 420, H = 250, INK = "#1F3F77", ASK = "#B3471B", OK = "#0F6868";
  var Q = [["Which number is right?", "Số nào đúng?"], ["What stood here first?", "Lúc đầu ghi số nào?"], ["Why, when and who?", "Vì sao, khi nào, ai sửa?"]];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function open(v) { return [v.step < 3, v.way === 1 && v.step > 1, v.step > 1 && !(v.way === 0 && v.step === 4)]; }
  function text(x, y, s, style, size) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="start" style="font-size:' + (size || 13) + "px;" + (style || "") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { open: open(v).filter(Boolean).length, say: v.step === 1 ? "first" : (v.way ? "e" : "s") + v.step };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], hand = ink("fill", INK) + ";font-style:italic", k, on = open(v);
      var wrong = vi ? "16,2 g" : "16.2 g", right = vi ? "12,6 g" : "12.6 g";
      /* the page */
      out.push('<rect x="10" y="12" width="400" height="118" stroke-width="1" style="' + ink("stroke", "#5F6B78") + ";" + ink("fill", "#E0C46A") + ';fill-opacity:0.16"/>');
      for (k = 0; k < 3; k++) out.push('<line class="grid" x1="16" y1="' + (50 + 32 * k) + '" x2="404" y2="' + (50 + 32 * k) + '"/>');
      out.push(text(24, 43, vi ? "đĩa không" : "dish, empty", hand, 15) + text(150, 43, vi ? "3,0 g" : "3.0 g", hand, 15));
      out.push(text(24, 75, vi ? "đĩa + muối" : "dish + salt", hand, 15));
      if (v.way === 0 || v.step === 1) out.push(text(150, 75, wrong, hand, 15));
      if (v.way === 0 && v.step > 1) out.push('<line x1="144" y1="71" x2="200" y2="69" stroke-width="2" style="' + ink("stroke", INK) + '"/>');
      if (v.way === 1 && v.step > 1) out.push('<path d="M144 60L156 57L170 60L184 57L202 60L199 70L203 79L186 82L170 79L156 82L143 79L147 70Z" style="' + ink("fill", "#8A8270") + ';fill-opacity:0.4"/>');
      if (v.step > 2) out.push(text(v.way ? 150 : 222, 75, right, hand, 15));
      if (v.way === 0 && v.step > 3) out.push(text(24, 107, vi ? "nhìn nhầm chữ số, đã đọc lại. 17/4, L." : "digits swapped, read again. 17 April, L.", hand, 15));
      /* the reader */
      out.push(text(14, 156, vi ? "Một năm sau, có người hỏi:" : "A year later somebody asks:", "font-weight:600"));
      Q.forEach(function (q, i) {
        var y = 180 + 25 * i, idle = i === 2 && v.step === 1 || i === 1 && v.step === 1;
        if (idle) return;
        out.push('<circle cx="22" cy="' + (y - 5) + '" r="6" stroke-width="1.3" style="' + ink("stroke", on[i] ? ASK : OK) + ";" + (on[i] ? ink("fill", ASK) : "fill:none") + '"/>');
        out.push(text(38, y, q[vi], on[i] ? "" : "opacity:0.6"));
        if (!on[i]) out.push(text(230, y, vi ? "trang giấy đã trả lời" : "the page says it", ink("fill", OK)));
      });
      return out.join("");
    },
  };
})());
