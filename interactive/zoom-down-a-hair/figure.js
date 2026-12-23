/* E1, chapter 2: five looks at a hair, each ten to a hundred times nearer; see figure.yaml. Each picture is drawn to scale: `wide`
   is the width of the picture in nanometres. The still picture is figs/E1/e1-02-zoom-down-a-hair.py. */
chbFigure("zoom-down-a-hair", (function () {
  var W = 400, H = 240, HAIR = "#92602F", INSIDE = "#EAD3B5";
  var LOOKS = [{ say: "hair", size: 70000, wide: 200000, name: "70 µm" }, { say: "steps", size: 6500, wide: 26000, name: "6.5 µm" },
    { say: "scale", size: 500, wide: 2600, name: "0.5 µm" }, { say: "threads", size: 9, wide: 50, name: "9 nm" }, { say: "bond", size: 0.21, wide: 1.05, name: "0.21 nm" }];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = LOOKS[v.look - 1];
      return { times: LOOKS[0].size / a.size, say: a.say };
    },
    draw: function (v, m, t) {
      var a = LOOKS[v.look - 1], s = W / a.wide, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j, x, y, L = a.size * s;
      function path(d, fill, wide) {
        out.push('<path d="' + d + '" fill="' + fill + '" stroke="' + HAIR + '" stroke-width="' + wide + '" stroke-linejoin="round"/>');
      }
      function P(x, y) { return t.f2(x) + " " + t.f2(y); }
      function bar(x0, y0, x1, y1) {
        var up = x0 === x1, e = up ? [5, 0] : [0, 5];
        out.push('<path d="M' + P(x0, y0) + "L" + P(x1, y1) + "M" + P(x0 - e[0], y0 - e[1]) + "L" + P(x0 + e[0], y0 + e[1]) + "M" + P(x1 - e[0], y1 - e[1]) + "L" + P(x1 + e[0], y1 + e[1]) +
          '" fill="none" stroke="#BE123C" stroke-width="2"/>');
      }
      function lab(x, y, words, anchor) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "middle") + '">' + words + "</text>");
      }
      function name() { return t.lang === "vi" ? a.name.replace(".", ",") : a.name; }
      if (v.look === 1) {
        out.push('<rect x="0" y="' + t.f2(H / 2 - L / 2) + '" width="' + W + '" height="' + t.f2(L) + '" fill="' + INSIDE + '"/>');
        for (k = 0; k * 6500 * s < W + 20; k++) {
          x = k * 6500 * s;
          path("M" + P(x - 8, H / 2 - L / 2) + "Q" + P(x + 8 + 3 * Math.sin(2 * k), H / 2 + 6 * Math.sin(5 * k)) + " " + P(x - 8, H / 2 + L / 2), "none", 0.8);
        }
        path("M" + P(0, H / 2 - L / 2) + "H" + W + "M" + P(0, H / 2 + L / 2) + "H" + W, "none", 1.4);
        bar(300, H / 2 - L / 2, 300, H / 2 + L / 2);
        out.push('<rect x="308" y="' + (H / 2 - 9) + '" width="46" height="18" fill="' + INSIDE + '"/>');
        lab(331, H / 2 + 4, name());
      } else if (v.look < 4) {
        var pitch = 6500 * s, th = 500 * s, lift = th * 0.55, base = v.look === 2 ? 130 : 95, x0 = v.look === 2 ? -0.5 * pitch : 250 - pitch;
        out.push('<rect x="0" y="' + t.f2(base + 3 * th) + '" width="' + W + '" height="' + H + '" fill="' + INSIDE + '"/>');
        for (k = 6; k >= -7; k--) {                                // a plate lies on the next one, and its free end points to the right
          x = x0 + k * pitch;
          y = base;
          path("M" + P(x - 6 * pitch, y + 7 * lift + th) + "L" + P(x + pitch, y) + "V" + P(x + pitch, y + th).split(" ")[1] + "L" + P(x - 6 * pitch, y + 7 * lift + 2 * th) + "Z", INSIDE, 1.2);
        }
        if (v.look === 2) {
          bar(x0 + pitch, 104, x0 + 2 * pitch, 104);
          lab(x0 + 1.5 * pitch, 94, name());
        } else {
          bar(262, base, 262, base + th);
          lab(270, base + th / 2 + 4, name(), "start");
        }
      } else if (v.look === 4) {
        out.push('<rect x="0" y="0" width="' + W + '" height="' + H + '" fill="' + INSIDE + '" fill-opacity="0.5"/>');
        for (j = -1; j < 5; j++) {
          for (k = -1; k < 7; k++) {
            x = (k + (Math.abs(j) % 2) / 2) * L + 20;
            y = 30 + j * L * Math.sqrt(3) / 2;
            path("M" + P(x - 0.39 * L, y) + "a" + t.f2(0.39 * L) + " " + t.f2(0.39 * L) + " 0 1 0 " + t.f2(0.78 * L) + " 0a" + t.f2(0.39 * L) + " " + t.f2(0.39 * L) + " 0 1 0 " + t.f2(-0.78 * L) + " 0Z", "#C9A06B", 1);
          }
        }
        x = 20 + 2 * L; y = 30 + L * Math.sqrt(3);
        bar(x, y, x + L, y);
        out.push('<rect x="' + t.f2(x + L / 2 - 19) + '" y="' + t.f2(y + 6) + '" width="38" height="17" rx="3" fill="#FFFFFF" fill-opacity="0.85"/>');
        out.push('<text x="' + t.f2(x + L / 2) + '" y="' + t.f2(y + 19) + '" text-anchor="middle" font-size="12" fill="#1a1a1a">' + name() + "</text>");
      } else {
        y = 116;
        path("M" + P(W / 2 - L / 2, y) + "L" + P(W / 2 + L / 2, y), "none", 7);
        path("M" + P(W / 2 - L / 2, y) + "L" + P(W / 2 - L / 2 - 0.05 * s, y + 0.175 * s) + "M" + P(W / 2 + L / 2, y) + "L" + P(W / 2 + L / 2 + 0.05 * s, y - 0.175 * s), "none", 4);
        out.push('<rect x="0" y="' + t.f2(y + 0.175 * s) + '" width="' + W + '" height="16" fill="' + HAIR + '"/><rect x="0" y="' + t.f2(y - 0.175 * s - 16) + '" width="' + W + '" height="16" fill="' + HAIR + '"/>');
        [-1, 1].forEach(function (d) {
          x = W / 2 + d * L / 2;
          out.push('<circle cx="' + t.f2(x) + '" cy="' + y + '" r="19" fill="#FACC15" stroke="#1a1a1a"/><text x="' + t.f2(x) + '" y="' + (y + 5) + '" text-anchor="middle" font-size="15" fill="#1a1a1a">S</text>');
        });
        bar(W / 2 - L / 2, y + 34, W / 2 + L / 2, y + 34);
        lab(W / 2, y + 54, name());
        lab(12, y - 0.175 * s - 24, t.lang === "vi" ? "một chuỗi" : "one chain", "start");
      }
      return out.join("");
    },
  };
})());
