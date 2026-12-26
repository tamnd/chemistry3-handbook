/* F6, chapter 12: a sack of nitrogen at a fork, in six moments from 1913 to 1919. No road has a width, for no source gives the shares. See figure.yaml. */
chbFigure("brd-two-roads", (function () {
  var W = 460, H = 250, FIELD = "#4D7C0F", ARMY = "#7F1D1D", BLUE = "#1D4ED8", GREY = "#6B7280", SOIL = "#8A6B4A";
  var WHEN = { en: ["Sept 1913", "Sept 1914", "May 1915", "1916", "Nov 1918", "Nov 1919"], vi: ["9.1913", "9.1914", "5.1915", "1916", "11.1918", "11.1919"] };
  // the road to the army: 0 not open, 1 promised, 2 open, 3 its end; and the number of works
  var ROAD = [0, 1, 2, 2, 3, 3], WORKS = [1, 1, 1, 2, 2, 2];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { works: WORKS[v.step - 1], say: "s" + v.step }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", s = v.step - 1, when = WHEN[vi ? "vi" : "en"], k, x;
      function words(p, q, text, more) { out.push('<text class="lab" x="' + p + '" y="' + q + '" ' + (more || "") + ">" + text + "</text>"); }
      // the works, one or two
      for (k = 0; k < WORKS[s]; k += 1) {
        x = 14 + 58 * k;
        out.push('<path d="M' + x + " 130V92H" + (x + 8) + "V62H" + (x + 16) + "V92H" + (x + 22) + "V70H" + (x + 30) + "V92H" + (x + 50) + 'V130Z" fill-opacity="0.35" stroke-width="1.6" fill="' + GREY + '" ' + ink("stroke", GREY) + "/>");
      }
      words(14, 150, vi ? (m.works > 1 ? "hai nhà máy" : "một nhà máy") : (m.works > 1 ? "two works" : "one works"));
      // the way to the fork, and the two roads
      out.push('<path d="M' + (m.works > 1 ? 128 : 70) + ' 112H196" fill="none" stroke-width="7" stroke-linecap="round" ' + ink("stroke", SOIL) + "/>");
      out.push('<path d="M196 112L262 62H322" fill="none" stroke-width="7" stroke-linecap="round" ' + ink("stroke", FIELD) + "/>");
      out.push('<path d="M196 112L262 160H322" fill="none" stroke-linecap="round" ' + (ROAD[s] === 2 ? 'stroke-width="7" ' : 'stroke-width="2.4" stroke-dasharray="' + (ROAD[s] === 1 ? "9 7" : "1 8") + '" ') + ink("stroke", ROAD[s] === 1 || ROAD[s] === 2 ? ARMY : GREY) + "/>");
      out.push('<circle cx="196" cy="112" r="' + (s === 1 || s === 5 ? 11 : 7) + '" ' + ink("fill", BLUE) + "/>");
      words(214, 117, s === 1 || s === 5 ? (vi ? "một quyết định" : "a decision") : "", 'font-weight="bold"');
      words(334, 60, vi ? "cánh đồng" : "the field", 'font-weight="bold"');
      words(334, 78, vi ? (ROAD[s] === 2 ? "phần: ?" : s < 2 ? "tất cả" : "") : (ROAD[s] === 2 ? "share: ?" : s < 2 ? "all of it" : ""));
      words(334, 158, vi ? "quân đội" : "the army", 'font-weight="bold"');
      words(334, 176, vi ? ["chưa mở", "đã hứa", "phần: ?", "phần: ?", "chiến tranh kết thúc", ""][s] : ["not open", "promised", "share: ?", "share: ?", "the war ends", ""][s]);
      // the line of time
      out.push('<line class="axis" x1="34" y1="212" x2="426" y2="212"/>');
      for (k = 0; k < 6; k += 1) {
        x = 45 + 74 * k;
        out.push('<circle cx="' + x + '" cy="212" r="' + (k === s ? 7 : 4) + '" ' + (k <= s ? ink("fill", BLUE) : 'fill="none" ' + ink("stroke", GREY)) + "/>");
        words(x, 236, when[k], 'text-anchor="middle"' + (k === s ? ' font-weight="bold"' : ""));
      }
      return out.join("");
    },
  };
})());
