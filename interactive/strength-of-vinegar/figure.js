/* F2, chapter 2: acetic acid in water, from vinegar to the undiluted acid. One hundred squares show the share of acid, and the
   label beside them changes at the borders of the common list (entry 607-002-00-6). The outlines are those of
   figs/F2/_f2_ghs.py with fewer points. The still twin is figs/F2/f2-02-strength-of-vinegar.py. */
chbFigure("strength-of-vinegar", (function () {
  var W = 420, H = 212, ACID = "#B3471B", WATER = "#5B8DB8";
  // black and white shapes in thousandths of the half diagonal, y upward
  var SYMBOL = {
    GHS02: [["k", "M1 593l-25-79-10-177-34-102-21 30-33 106-18 21-26 11-8 0 5-47-19-115 6-47 17-43-37 26-47 63-28 25 12-172 40-112-65 21-78 69 47-197 28-63 31-45 36-30 53-23 167-24-64 22-54 36-44 54-24 62 50-30 69-10-55 98 6 69 36-55 58-31-2 70 31 116 1 69 45-51 29-58 15-146 30 29 39 23 22 38 3-53-7-34-21-42-35-43 51-1 57 27-54-88-85-72 63 4 56 15 47 26 42 38 32 47 23 58 13 66 4 86-12-31-22-21-66-20 36 53 23 69 3 72-17 61-4 9-55-72-47-29 20 61 1 89-13 66-29 54-25-132-23-30-33-13 7 59-6 47-87 194zM-283 -372l0-64 601 0 1 64z"]],
    GHS05: [["k", "M-653 -18l0-102 552 0 0 102-200 0-30-21-41-7-38 7-22 21zM57 399l-33-13-19-28 4-31 25-25 307-54 15-8-8-46 5-16 12-8-18-61 2-22 11-16 26 7 7 39-15 54 16 29-13 52 17 118-21-19-15-3zM-82 390l-266-46-18 3-25 22 20-125-16-51 2-19 11-14-19-74 10-42 23-1 14 28-17 85 14 5 8 16-8 58 306 62 25 28 1 31-24 27zM291 62l-62-12-7-12 5-19-56-5-14-14-1-18-29-4-15-17 5-30 34-13 13-28 29-8 11-27 30-10 115-4 84 8 56 21 39 4 0 21-8 0-118-29-184 5-4 4 12 7 95 1-20 21-108 0-21 10 110 5 0 21-138 0-10 6-2 8 12 6 138 0 0 22-99 0-7 7 7 7 139 2 5-26 15-19 60-22 3 21-43 13-17 22 0 11 65 14-35 11 23 10 58-32 73-6-1 21-66 5-68 36-21-13-29-3-29 5zM-253 143l-23-29-3-41-23-16-11-38-2 30 23 29-5 37-21 4 5-38-15-13-8-17 2-25-15-21 12-17 15 14 1-10 21 10 16 43 25 22 0 35 20 25zM-495 137l-16-13 21-27 1-34 27-24 4-28 45-38 15 14-16 24-1 34-21 20 5 38-21-2-6-38-5 2-7 41zM513 244l-25-31-2-38-20-15-10-34-15-15 5-20 30 25 7 31 24 22 0 36 22 26zM225 224l-16-13 19-28 1-32 24-23 13-41 22-14 3 20-15 20-5 27-21 15-2 37zM437 228l5-38-17-16-7-45-14-16 13-16 20 22 6 44 21 28-7 33zM289 212l-19-2-6-35 23-27 2-34 21-27 14 15-16 21-2 35-21 19z"], ["w", "M60 377l310-50-5-35-317 28-18 12-3 20 11 16zM-79 368l26-3 15-16-2-22-20-14-295-28-5 35zM286 37l45-17-68 1-18 11z"]],
    GHS07: [["k", "M-15 518l-48-11-45-27-24-31-5-34 73-489 13-24 22-19 55-7 36 22 18 36 71 498-18 39-38 27-49 17zM3 -192l-40-9-35-25-25-40-7-46 11-47 26-37 36-23 43-7 41 10 37 28 23 41 6 42-11 45-25 37-35 23z"]],
  };
  var WORDS = {
    none: { en: ["no picture, no word", "from the acid"], vi: ["acid không cho hình", "hay từ nào"] },
    irritant: { en: ["Causes skin irritation", "Causes serious eye irritation"], vi: ["Gây kích ứng da", "Gây kích ứng mắt nghiêm trọng"] },
    corrosive: { en: ["Causes severe skin burns", "and eye damage"], vi: ["Gây bỏng da nặng", "và tổn thương mắt"] },
    pure: { en: ["Flammable liquid and vapour", "Causes severe skin burns", "and eye damage"], vi: ["Chất lỏng và hơi dễ cháy", "Gây bỏng da nặng", "và tổn thương mắt"] },
  };
  var PICTURES = { none: [], irritant: ["GHS07"], corrosive: ["GHS05"], pure: ["GHS02", "GHS05"] };

  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function square(r, fill) { return '<path fill="' + fill + '" d="M' + r + " 0L0 " + r + "L-" + r + " 0L0 -" + r + 'z"/>'; }
  function pictogram(x, y, r, code) {
    return '<g transform="translate(' + x + " " + y + ") scale(" + r / 1000 + " " + -r / 1000 + ')">' + square(1000, "#FF0000") + square(841, "#FFFFFF") +
      SYMBOL[code].map(function (s) { return '<path fill="' + (s[0] === "k" ? "#000000" : "#FFFFFF") + '" d="' + s[1] + '"/>'; }).join("") + "</g>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { acid: v.w, water: 100 - v.w, pictures: v.w < 10 ? 0 : v.w < 100 ? 1 : 2, say: v.w < 10 ? "none" : v.w < 25 ? "irritant" : v.w < 100 ? "corrosive" : "pure" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, on, x0 = 14, y0 = 34, s = 15, codes = PICTURES[m.say], words = WORDS[m.say][vi ? "vi" : "en"];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", x0, 22, vi ? "100 g chất lỏng" : "100 g of the liquid", "start"));
      for (i = 0; i < 100; i++) {
        on = i < v.w;
        out.push('<rect x="' + (x0 + s * (i % 10)) + '" y="' + (y0 + s * (9 - Math.floor(i / 10))) + '" width="' + (s - 2) + '" height="' + (s - 2) + '" fill="' + (on ? ACID : WATER) + '" fill-opacity="' + (on ? 0.95 : 0.28) + '"/>');
      }
      out.push(text("lab", x0, 203, vi ? "đậm: acid, nhạt: nước" : "dark: acid, pale: water", "start"));
      out.push('<rect x="184" y="8" width="228" height="196" rx="6" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      out.push(text("lab", 298, 30, (vi ? "Acetic acid " : "Acetic acid, ") + (v.w === 100 ? (vi ? "không pha loãng" : "undiluted") : v.w + " %")));
      codes.forEach(function (c, k) { out.push(pictogram(298 + (k - (codes.length - 1) / 2) * 84, 78, 38, c)); });
      if (m.pictures) out.push(text("lab", 298, 135, m.say === "irritant" ? (vi ? "Cảnh báo" : "Warning") : (vi ? "Nguy hiểm" : "Danger")));
      for (i = 0; i < words.length; i++) out.push(text("lab", 298, (m.pictures ? 155 : 82) + 18 * i, words[i]));
      return out.join("");
    },
  };
})());
