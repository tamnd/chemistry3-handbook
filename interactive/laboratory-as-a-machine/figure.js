/* F6, chapter 10: one hundred invented substances and five questions. What a question stops goes on the shelf and stays there. */
chbFigure("laboratory-as-a-machine", (function () {
  var LEFT = [100, 80, 30, 10, 4, 2], BLUE = "#1D4ED8", ORANGE = "#B45309", GREEN = "#0F766E", GREY = "#6B7280";
  var ASK = [["New, and known what it is?", "Mới, và biết rõ là chất gì?"], ["Does it stain a fibre?", "Có nhuộm được sợi không?"], ["Does it hold in washing and light?", "Có bền khi giặt và phơi nắng?"],
    ["Can the works make it at a price?", "Nhà máy làm được với giá hợp lý?"], ["Will a dyer buy it?", "Thợ nhuộm có mua không?"]];
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  /* The place of a substance in the order in which the questions stop it: 0 to 99, spread over the square. */
  function order(i) { return (i * 37 + 11) % 100; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var a = LEFT[v.step], b = v.step ? LEFT[v.step - 1] : 100;
      return { left: a, stop: b - a, shelf: 100 - a, say: ["start", "new", "stain", "hold", "make", "sold"][v.step] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], i, k, r, on, last;
      function text(x, y, words, side, bold, faint) { out.push('<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '"' + (faint ? ' opacity="0.55"' : "") + ' text-anchor="' + side + '" x="' + x + '" y="' + y + '">' + words + "</text>"); }
      text(88, 18, vi ? "còn trong nhà" : "still in the house", "middle", true);
      for (i = 0; i < 100; i++) {
        r = order(i); on = r < m.left; last = !on && r < m.left + m.stop;
        out.push('<circle cx="' + (18 + 15.5 * (i % 10)) + '" cy="' + (36 + 15.5 * Math.floor(i / 10)) + '" r="5.6" stroke-width="' + (last ? 1.8 : 1) + '" ' +
          (on ? 'fill="' + (v.step === 5 ? GREEN : BLUE) + '" fill-opacity="0.75" ' + ink("stroke", v.step === 5 ? GREEN : BLUE) : 'fill="none" stroke-dasharray="2 2" ' + (last ? ink("stroke", ORANGE) : 'opacity="0.45" ' + ink("stroke", GREY))) + "/>");
      }
      ASK.forEach(function (q, j) {
        var y = 28 + 33 * j, here = j === v.step - 1, done = j < v.step;
        out.push('<rect x="178" y="' + y + '" width="222" height="25" rx="4" fill="' + (here ? ORANGE : "none") + '" fill-opacity="0.14" stroke-width="' + (here ? 2 : 0.8) + '" ' + ink("stroke", here ? ORANGE : GREY) + "/>");
        text(185, y + 17, q[vi ? 1 : 0], "start", here, !done);
        text(408, y + 17, done ? String(LEFT[j] - LEFT[j + 1]) + (vi ? " lên kệ" : " to the shelf") : "", "start", here);
      });
      text(178, 18, vi ? "câu hỏi" : "the question", "start", true);
      text(408, 18, vi ? "dừng lại" : "stopped", "start", true);
      out.push('<line x1="12" y1="272" x2="528" y2="272" stroke-width="4" ' + ink("stroke", "#8A6D3B") + "/>");
      text(12, 218, (vi ? "cái kệ: " : "the shelf: ") + m.shelf + (vi ? " chất, đều có bản mô tả" : " substances, each with a description"), "start", true);
      for (k = 0; k < m.shelf; k++) {
        on = k >= m.shelf - m.stop;
        out.push('<rect x="' + (16 + 10.3 * (k % 49)) + '" y="' + (k < 49 ? 250 : 229) + '" width="8" height="18" rx="1.5" fill="' + (on ? ORANGE : BLUE) + '" fill-opacity="0.35" stroke-width="1" ' + ink("stroke", on ? ORANGE : BLUE) + "/>");
      }
      return out.join("");
    }
  };
})());
