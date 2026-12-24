/* O1, chapter 14: the twenty cards in a mixed order, each with three strips. The formulas come from structures/ and are turned into SVG by a
   program: [width, drawing]. The words follow the cards and the table of the chapter. */
chbFigure("card-shuffler", (function () {
  var W = 420, H = 240, INKS = ["#0F6868", "#B45309", "#1D4ED8", "#BE123C", "#86198F"], ORDER = [3, 12, 17, 6, 1, 20, 9, 14, 5, 11, 16, 8, 19, 2, 10, 15, 4, 18, 13, 7];
  // ask: the molecules; by: the partner in words, or ion: its formula; gate: the gates that decide, from 0; out, words: the answer; why: the reason.
  var CARDS = [
    { ask: [[58.4, '<path class="line" style="stroke-width:0.9" d="M0 -5.6L19.5 -16.8M4 -3.5L19.3 -12.4M19.5 -16.8L38.9 -5.6M38.9 -5.6L58.4 -16.8M38.9 -5.6L38.9 16.8"/>']],
      by: ["hydrogen chloride", "hydrogen chloride"], ion: 0, gate: [2],
      out: [[51.4, '<path class="line" style="stroke-width:0.9" d="M51.4 -6.7L34.3 3.2M34.3 3.2L34.3 17.6M34.3 3.2L17.1 -6.7M17.1 -6.7L0 3.2M17.1 -6.7L17.1 -26.5"/><text x="34.3" y="26.9" text-anchor="middle" font-size="11.0" fill="#418058">Cl</text>'], [56.2, '<path class="line" style="stroke-width:0.9" d="M44.2 -17.1L34.3 0M34.3 0L24.4 17.1M34.3 0L44.7 6M34.3 0L17.1 -9.9M17.1 -9.9L0 0"/><text x="51.4" y="13.8" text-anchor="middle" font-size="11.0" fill="#418058">Cl</text>']],
      words: ["two chlorides", "hai chloride"],
      why: ["The first cation sits beside a branched carbon atom. A hydrogen atom moves|over with its pair. Some cations are caught before this, and some after.", "Cation đầu tiên nằm cạnh một carbon có nhánh. Một nguyên tử hydrogen chuyển|sang cùng cặp electron. Có cation bị bắt trước đó, có cation bị bắt sau đó."] },
    { ask: [[58.4, '<path class="line" style="stroke-width:0.9" d="M0 18.5L19.5 7.2M19.5 7.2L38.9 18.5M38.9 18.5L58.4 7.2"/><path class="line" style="stroke-width:0.2" d="M19.5 7.2L17.2 -10.1L21.8 -10.1Z"/><path class="fill-ink" d="M19.5 7.2L17.2 -10.1L21.8 -10.1Z"/><text x="19.5" y="-11.3" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      by: 0, ion: [[43.6, '<path class="line" style="stroke-width:0.9" d="M0 3.8L18.9 -7.1M18.9 -7.1L33.6 1.4"/><text x="37.8" y="7.6" text-anchor="middle" font-size="11.0" fill="#81763A">S</text><text x="43.6" y="1.9" text-anchor="middle" font-size="11.0" fill="#81763A">−</text>']], gate: [3],
      out: [[69.9, '<path class="line" style="stroke-width:0.9" d="M17.2 -9.6L16.6 -8.6M14.7 -11.4L13.8 -9.8M12.3 -13.2L11 -11M9.9 -14.9L8.3 -12.2M7.4 -16.7L5.5 -13.4M5 -18.5L2.8 -14.7M2.6 -20.3L0 -15.9M18.4 -8.2L31.1 -15.5M40.1 -15.5L52.7 -8.2M52.7 -8.2L69.9 -18.1M18.4 -8.2L18.4 11.6M18.4 11.6L35.6 21.5"/><text x="35.6" y="-14.3" text-anchor="middle" font-size="11.0" fill="#81763A">S</text>']],
      words: ["turned:|R gives S", "đảo cấu hình:|R cho S"],
      why: ["Sulfur is a rich pair and a weak base, so it goes to carbon.|It comes from behind, and the centre turns.", "Sulfur có cặp electron giàu nhưng là base yếu, nên nó đến với carbon.|Nó đến từ phía sau, và tâm bị đảo."] },
    { ask: [[38.9, '<path class="line" style="stroke-width:0.9" d="M0 12.9L19.5 1.6M19.5 1.6L38.9 -9.6M19.5 1.6L30.7 21.1M19.5 1.6L11.2 -12.7"/><text x="8.2" y="-14.0" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      by: ["water", "nước"], ion: 0, gate: [2],
      out: [[36.3, '<path class="line" style="stroke-width:0.9" d="M4.9 10.8L20.6 1.7M20.6 1.7L36.3 -7.4M20.6 1.7L29.7 17.4M20.6 1.7L14.6 -8.6"/><text x="11.5" y="-10.2" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="3.8" y="-10.2" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>'], [31.4, '<path class="line" style="stroke-width:0.9" d="M0 13.6L15.7 4.5M17.3 4.5L17.3 -13.6M14.2 4.5L14.2 -13.6M15.7 4.5L31.4 13.6"/>']],
      words: ["much and|a little", "nhiều|và ít"],
      why: ["The carbon atom is shut from behind, so bromide leaves first.|The cation is caught by water or loses a proton.", "Carbon bị chắn từ phía sau, nên ion bromide rời đi trước.|Cation bị nước bắt lấy hoặc mất một proton."] },
    { ask: [[63.1, '<path class="line" style="stroke-width:0.9" d="M50.1 -19.5L38.9 0M38.9 0L27.7 19.5M38.9 0L51.8 7.4M38.9 0L19.5 -11.2M19.5 -11.2L0 0"/><text x="58.4" y="15.0" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      by: 0, ion: [[44, '<path class="line" style="stroke-width:0.9" d="M0 3.8L18.9 -7.1M18.9 -7.1L32.5 0.8"/><text x="37.8" y="7.6" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="44" y="1.4" text-anchor="middle" font-size="11.0" fill="#C30503">−</text>']], gate: [4],
      out: [[51.4, '<path class="line" style="stroke-width:0.9" d="M0 -14.8L17.1 -4.9M17.1 -4.9L17.1 14.8M17.1 -4.9L34.3 -14.8M20.6 -3.1L34.2 -10.9M34.3 -14.8L51.4 -4.9"/>'], [51.4, '<path class="line" style="stroke-width:0.9" d="M0 -5L17.1 -14.8M17.1 -14.8L34.3 -5M34.3 -5L51.4 -14.8M32.6 -5L32.6 14.8M36 -5L36 14.8"/>']],
      words: ["about|70 : 30", "khoảng|70 : 30"],
      why: ["The base takes a hydrogen atom from a neighbour of the carbon atom with bromine.|The pass to the inner alkene is lower, so this alkene has the larger share.", "Base lấy một hydrogen ở carbon bên cạnh carbon mang bromine.|Đèo dẫn đến alkene bên trong thấp hơn, nên alkene này chiếm phần lớn."] },
    { ask: [[63.1, '<path class="line" style="stroke-width:0.9" d="M8.2 -19.5L19.5 0M19.5 0L30.7 19.5M19.5 0L0 11.2M19.5 0L38.9 -11.2M38.9 -11.2L51.8 -3.8"/><text x="58.4" y="3.8" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      by: 0, ion: [[44, '<path class="line" style="stroke-width:0.9" d="M0 3.8L18.9 -7.1M18.9 -7.1L32.5 0.8"/><text x="37.8" y="7.6" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="44" y="1.4" text-anchor="middle" font-size="11.0" fill="#C30503">−</text>']], gate: [3],
      out: [[56.5, '<path class="line" style="stroke-width:0.9" d="M7.2 -17.1L17.1 0M17.1 0L27 17.1M17.1 0L0 9.9M17.1 0L34.3 -9.9M34.3 -9.9L44.5 -4"/><text x="51.4" y="3.8" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      words: ["nearly all of it|is still there", "gần như vẫn|còn nguyên"],
      why: ["Three methyl groups stand in the way, there is no hydrogen atom to take,|and a primary cation is too poor.", "Ba nhóm methyl chắn đường, không có hydrogen nào để lấy,|và cation bậc một quá nghèo electron."] },
    { ask: [[60.1, '<path class="line" style="stroke-width:0.9" d="M60.1 6.8L40.6 -4.5M58.4 9.7L38.9 -1.5M56.6 12.7L37.2 1.5M38.9 -1.5L19.5 -12.7M19.5 -12.7L0 -1.5"/>']],
      by: ["a strong base,|then bromoethane", "một base mạnh,|rồi bromoethane"], ion: 0, gate: [0],
      out: [[85.7, '<path class="line" style="stroke-width:0.9" d="M85.7 5L68.6 14.8M68.6 14.8L51.4 5M53 2.3L35.8 -7.6M51.4 5L34.3 -5M49.9 7.6L32.8 -2.3M34.3 -5L17.1 -14.8M17.1 -14.8L0 -5"/>']],
      words: ["two carbon|atoms more", "thêm hai|nguyên tử carbon"],
      why: ["The base takes the proton at the end of the triple bond. The pair that is left|goes to the open carbon atom of bromoethane.", "Base lấy proton ở đầu liên kết ba. Cặp electron còn lại|đi đến nguyên tử carbon rộng mở của bromoethane."] },
    { ask: [[50.3, '<path class="line" style="stroke-width:0.9" d="M50.3 19.3L33.5 9.7M33.5 9.7L33.5 -9.7M30.2 7.6L30.2 -7.6M33.5 -9.7L16.8 -19.3M16.8 -19.3L0 -9.7M0 -9.7L0 9.7M0 9.7L16.8 19.3M16.8 19.3L33.5 9.7"/>']],
      by: ["hydrogen bromide", "hydrogen bromide"], ion: 0, gate: [2],
      out: [[53.8, '<path class="line" style="stroke-width:0.9" d="M53.8 0.4L34.3 3.8M34.3 3.8L39.1 17M34.3 3.8L34.3 -16M34.3 -16L17.1 -25.9M17.1 -25.9L0 -16M0 -16L0 3.8M0 3.8L17.1 13.7M17.1 13.7L34.3 3.8"/><text x="41.1" y="26.2" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      words: ["no hand", "không có đối quang"],
      why: ["The proton goes where it leaves the tertiary cation.|Two arms of the ring are alike, so there is no hand.", "Proton đi đến nơi mà nó để lại cation bậc ba.|Hai nhánh của vòng giống nhau, nên không có đồng phân đối quang."] },
    { ask: [[33.5, '<path class="line" style="stroke-width:0.9" d="M33.5 9.7L33.5 -9.7M30.2 7.6L30.2 -7.6M33.5 -9.7L16.8 -19.3M16.8 -19.3L0 -9.7M0 -9.7L0 9.7M0 9.7L16.8 19.3M16.8 19.3L33.5 9.7"/>']],
      by: ["bromine", "bromine"], ion: 0, gate: [3],
      out: [[49.6, '<path class="line" style="stroke-width:0.2" d="M19.9 8.6L13.2 15.2L10.8 11Z"/><path class="line" style="stroke-width:0.9" d="M19.9 8.6L34.7 17.2M34.7 17.2L49.6 8.6M49.6 8.6L49.6 -8.6M49.6 -8.6L34.7 -17.2M34.7 -17.2L19.9 -8.6M19.9 -8.6L19.9 8.6M19.2 -9.8L18.5 -8.6M17.7 -11.2L16.6 -9.2M16.2 -12.6L14.6 -9.7M14.7 -13.9L12.7 -10.3M13.3 -15.3L10.7 -10.9"/><path class="fill-ink" d="M19.9 8.6L13.2 15.2L10.8 11Z"/><text x="5" y="21.0" text-anchor="middle" font-size="11.0" fill="#691310">Br</text><text x="5" y="-13.3" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>'], [49.6, '<path class="line" style="stroke-width:0.9" d="M18.5 8.6L19.2 9.8M16.6 9.2L17.7 11.2M14.6 9.7L16.2 12.6M12.7 10.3L14.7 13.9M10.7 10.9L13.3 15.3M19.9 8.6L34.7 17.2M34.7 17.2L49.6 8.6M49.6 8.6L49.6 -8.6M49.6 -8.6L34.7 -17.2M34.7 -17.2L19.9 -8.6M19.9 -8.6L19.9 8.6"/><path class="line" style="stroke-width:0.2" d="M19.9 -8.6L10.8 -11L13.2 -15.2Z"/><path class="fill-ink" d="M19.9 -8.6L10.8 -11L13.2 -15.2Z"/><text x="5" y="21.0" text-anchor="middle" font-size="11.0" fill="#691310">Br</text><text x="5" y="-13.3" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      words: ["both hands", "cả hai đối quang"],
      why: ["The bridge of bromine covers one side of the ring,|and bromide opens it from the other side.", "Cầu bromine che một phía của vòng,|và ion bromide mở cầu từ phía bên kia."] },
    { ask: [[58.4, '<path class="line" style="stroke-width:0.9" d="M0 6.7L19.5 -4.6M19.5 -4.6L38.9 6.7M23.4 -6.7L38.8 2.2M38.9 6.7L58.4 -4.6"/>'], [38.9, '<path class="line" style="stroke-width:0.9" d="M0 -5.6L19.5 -16.8M19.5 -16.8L38.9 -5.6M19.6 -12.4L35 -3.5M38.9 -5.6L38.9 16.8"/>']],
      by: ["bromine, with each|of the two", "bromine, với từng|chất trong hai chất"], ion: 0, gate: [3],
      out: [[42.9, '<path class="line" style="stroke-width:0.9" d="M42.9 -4.1L28.6 4.1M28.6 4.1L14.3 -4.1M15 -5.6L13.6 -5.6M15.4 -8L13.1 -8M15.9 -10.4L12.7 -10.4M16.4 -12.8L12.2 -12.8M16.8 -15.2L11.7 -15.2M14.3 -4.1L0 4.1"/><path class="line" style="stroke-width:0.2" d="M28.6 4.1L31 15.2L26.1 15.2Z"/><path class="fill-ink" d="M28.6 4.1L31 15.2L26.1 15.2Z"/><text x="28.6" y="24.5" text-anchor="middle" font-size="11.0" fill="#691310">Br</text><text x="14.3" y="-16.8" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>'], [42.9, '<path class="line" style="stroke-width:0.9" d="M42.9 -4.1L28.6 4.1M28.6 4.1L14.3 -4.1M14.3 -4.1L0 4.1"/><path class="line" style="stroke-width:0.2" d="M28.6 4.1L31 15.2L26.1 15.2ZM14.3 -4.1L11.9 -15.2L16.7 -15.2Z"/><path class="fill-ink" d="M28.6 4.1L31 15.2L26.1 15.2ZM14.3 -4.1L11.9 -15.2L16.7 -15.2Z"/><text x="28.6" y="24.5" text-anchor="middle" font-size="11.0" fill="#691310">Br</text><text x="14.3" y="-16.8" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      words: ["E: meso|Z: the pair", "E: dạng meso|Z: hai đối quang"],
      why: ["It is the same step from two sides,|but the two molecules have different shapes.", "Đây là cùng một bước từ hai phía,|nhưng hai phân tử có hình dạng khác nhau."] },
    { ask: [[50.3, '<path class="line" style="stroke-width:0.9" d="M50.3 19.3L33.5 9.7M33.5 9.7L33.5 -9.7M30.2 7.6L30.2 -7.6M33.5 -9.7L16.8 -19.3M16.8 -19.3L0 -9.7M0 -9.7L0 9.7M0 9.7L16.8 19.3M16.8 19.3L33.5 9.7"/>']],
      by: ["borane,|then a peroxide", "borane,|rồi một peroxide"], ion: 0, gate: [0, 3],
      out: [[63, '<path class="line" style="stroke-width:0.2" d="M28.7 10.6L12.7 22.6L10.3 18.4Z"/><path class="line" style="stroke-width:0.9" d="M28.7 10.6L45.8 20.5M45.8 20.5L63 10.6M63 10.6L63 -9.2M63 -9.2L45.8 -19.1M45.8 -19.1L28.7 -9.2M28.7 -9.2L28.7 10.6M27.5 -10.7L26.8 -9.5M25.2 -12.5L24.1 -10.6M23 -14.4L21.3 -11.6M20.7 -16.2L18.6 -12.6M18.4 -18.1L15.9 -13.7"/><path class="fill-ink" d="M28.7 10.6L12.7 22.6L10.3 18.4Z"/><text x="11.5" y="-15.3" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="3.8" y="-15.3" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>']],
      words: ["and its|mirror image", "và ảnh|trong gương"],
      why: ["Boron goes to the carbon atom with fewer neighbours, and hydrogen comes to the|same side. Then the O−H group takes the exact place of boron.", "Boron đến nguyên tử carbon có ít nhóm hơn, và hydrogen đến cùng phía.|Sau đó nhóm O−H chiếm đúng chỗ của boron."] },
    { ask: [[58.4, '<path class="line" style="stroke-width:0.9" d="M0 5.6L19.5 -5.6M4 7.7L19.3 -1.1M19.5 -5.6L38.9 5.6M38.9 5.6L58.4 -5.6M39 1.1L54.4 -7.7"/>']],
      by: ["hydrogen bromide,|once cold, once warm", "hydrogen bromide,|khi lạnh và khi ấm"], ion: 0, gate: [4],
      out: [[42.9, '<path class="line" style="stroke-width:0.9" d="M0 -5.8L14.3 -14.1M2.9 -4.3L14.2 -10.8M14.3 -14.1L28.6 -5.8M28.6 -5.8L42.9 -14.1M28.6 -5.8L28.6 5.3"/><text x="28.6" y="14.5" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>'], [62.2, '<path class="line" style="stroke-width:0.9" d="M0 3.2L14.3 -5.1M14.3 -5.1L28.6 3.2M17.2 -6.6L28.5 -0.1M28.6 3.2L42.9 -5.1M42.9 -5.1L50.2 -0.8"/><text x="57.2" y="7.0" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      words: ["cold about 71 : 29|warm 15 : 85", "lạnh khoảng 71 : 29|ấm 15 : 85"],
      why: ["In the cold the lower pass decides. In the warm the way back is open too,|and the more stable product gets the larger share.", "Khi lạnh, đèo thấp hơn quyết định. Khi ấm, đường về cũng mở,|và sản phẩm bền hơn chiếm phần lớn."] },
    { ask: [[38.9, '<path class="line" style="stroke-width:0.9" d="M0 16.8L19.5 5.6M19.5 5.6L38.9 16.8M19.5 5.6L19.5 -16.8"/>']],
      by: ["bromine in light", "bromine dưới ánh sáng"], ion: 0, gate: [4],
      out: [[34.3, '<path class="line" style="stroke-width:0.9" d="M0 11.6L17.1 1.7M17.1 1.7L34.3 -8.2M17.1 1.7L27 18.9M17.1 1.7L10.4 -10"/><text x="7.2" y="-11.6" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      words: ["the weakest|C−H bond goes", "liên kết C−H|yếu nhất đứt"],
      why: ["Bromine is choosy,|and the tertiary C−H bond is the weakest.", "Bromine rất kén chọn,|và liên kết C−H bậc ba là yếu nhất."] },
    { ask: [[38.9, '<path class="line" style="stroke-width:0.9" d="M0 4.6L19.5 -6.7M19.5 -6.7L38.9 4.6M19.6 -2.2L34.9 6.7"/>']],
      by: ["hydrogen bromide, once|with a radical to start", "hydrogen bromide, có và|không có gốc tự do"], ion: 0, gate: [0],
      out: [[52.2, '<path class="line" style="stroke-width:0.9" d="M0 6.3L15.7 -2.8M15.7 -2.8L31.4 6.3M31.4 6.3L40.2 1.2"/><text x="47.2" y="1.0" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>'], [31.4, '<path class="line" style="stroke-width:0.9" d="M0 15.3L15.7 6.3M15.7 6.3L31.4 15.3M15.7 6.3L15.7 -6.5"/><text x="15.7" y="-8.1" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      words: ["with a radical,|without one", "có gốc tự do,|không có gốc tự do"],
      why: ["With a radical a bromine atom arrives first, and without one a proton.|In both flasks the first to arrive goes to the end of the chain.", "Khi có gốc tự do, nguyên tử bromine đến trước. Khi không có, proton đến trước.|Trong cả hai bình, hạt đến trước gắn vào đầu mạch."] },
    { ask: [[39.9, '<path class="line" style="stroke-width:0.9" d="M3.1 12.2L21.5 1.6M21.5 1.6L39.9 -9M21.5 1.6L32.1 20M21.5 1.6L13.8 -11.6"/><text x="10.9" y="-12.8" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="3.6" y="-12.8" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>']],
      by: ["hydrogen chloride", "hydrogen chloride"], ion: 0, gate: [2],
      out: [[34.3, '<path class="line" style="stroke-width:0.9" d="M0 11.6L17.1 1.7M17.1 1.7L34.3 -8.2M17.1 1.7L27 18.9M17.1 1.7L10.4 -10"/><text x="7.2" y="-11.6" text-anchor="middle" font-size="11.0" fill="#418058">Cl</text>']],
      words: ["by a cation", "qua một cation"],
      why: ["The O−H group leaves as water after it has got a proton.|The cation that is left is tertiary, and chloride catches it.", "Nhóm O−H rời đi dưới dạng nước sau khi đã nhận một proton.|Cation còn lại là bậc ba, và ion chloride bắt lấy nó."] },
    { ask: [[59.3, '<path class="line" style="stroke-width:0.9" d="M43.3 14L32.4 7.7M32.4 7.7L32.4 -11M29.2 5.8L29.2 -9M32.4 -11L16.2 -20.3M16.2 -20.3L0 -11M16.1 -16.6L3.3 -9.2M0 -11L0 7.7M0 7.7L16.2 17.1M3.3 6L16.1 13.4M16.2 17.1L32.4 7.7"/><text x="48.6" y="21.0" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="55.7" y="21.0" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>'], [49.6, '<path class="line" style="stroke-width:0.9" d="M0 4L19.5 -7.2M19.5 -7.2L33.6 0.9"/><text x="38.9" y="7.8" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="46" y="7.8" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>']],
      by: ["hydroxide, with each|of the two", "hydroxide, với từng|chất trong hai chất"], ion: 0, gate: [2],
      out: [],
      words: ["phenol: nearly all an ion|ethanol: about 1 in 80|(1 mol/L of hydroxide)", "phenol: gần như toàn bộ là ion|ethanol: khoảng 1 trong 80|(hydroxide 1 mol/L)"],
      why: ["In the ion of phenol the charge is spread into the ring.|In the ion of ethanol it stays on oxygen.", "Trong ion của phenol, điện tích trải vào vòng.|Trong ion của ethanol, điện tích ở lại trên oxygen."] },
    { ask: [[37.4, '<path class="line" style="stroke-width:0.9" d="M37.4 -17.2L22.9 0M22.9 0L37.4 17.2M22.9 0L3.5 -11.2M3.5 -11.2L3.5 6.1M8.8 8.2L22.9 0"/><text x="3.5" y="15.0" text-anchor="middle" font-size="11.0" fill="#C30503">O</text>']],
      by: ["methanol and an acid,|or methanol and methoxide", "methanol và acid,|hoặc với methoxide"], ion: 0, gate: [2, 3],
      out: [[55.5, '<path class="line" style="stroke-width:0.9" d="M51.8 -18.3L51.8 -8.2M46.2 0.4L38.4 4.9M38.4 4.9L46.1 18.3M38.4 4.9L30.6 -8.5M38.4 4.9L24.9 12.7M24.9 12.7L17.2 8.2"/><text x="51.8" y="1.0" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="11.5" y="8.8" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="3.8" y="8.8" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>'], [65, '<path class="line" style="stroke-width:0.9" d="M0 7.8L7.8 3.3M19.1 3.3L26.9 7.8M26.9 7.8L40.3 0M40.3 0L32.5 -13.4M40.3 0L48 13.4M40.3 0L48.1 -4.5"/><text x="13.4" y="3.8" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="53.7" y="-4.0" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="61.2" y="-4.0" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>']],
      words: ["acid,|base", "acid,|base"],
      why: ["With acid methanol comes to the crowded carbon atom, which bears most of the|plus charge. With methoxide the ion goes to the open one.", "Với acid, methanol đến carbon đông nhóm, nơi mang phần lớn điện tích dương.|Với methoxide, ion đến nguyên tử carbon rộng mở."] },
    { ask: [[68.2, '<path class="line" style="stroke-width:0.9" d="M48.2 22.6L55.5 9.9M55.5 9.9L62.9 -2.8M55.5 9.9L68.2 17.3M42.8 2.6L42.8 -12.1M42.8 -12.1L30.1 -19.4M30.1 -19.4L17.4 -12.1M17.4 -12.1L17.4 2.6M17.4 2.6L30.1 9.9M30.1 9.9L42.8 2.6"/><path class="line" style="stroke-width:0.2" d="M42.8 2.6L56.7 7.9L54.4 11.9ZM17.4 -12.1L10.2 -13.6L12.5 -17.6Z"/><path class="fill-ink" d="M42.8 2.6L56.7 7.9L54.4 11.9ZM17.4 -12.1L10.2 -13.6L12.5 -17.6Z"/><text x="4.7" y="-15.5" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>'], [68.2, '<path class="line" style="stroke-width:0.9" d="M48.2 22.6L55.5 9.9M55.5 9.9L62.9 -2.8M55.5 9.9L68.2 17.3M42.8 2.6L42.8 -12.1M42.8 -12.1L30.1 -19.4M30.1 -19.4L17.4 -12.1M17.4 -12.1L17.4 2.6M17.4 2.6L30.1 9.9M30.1 9.9L42.8 2.6"/><path class="line" style="stroke-width:0.8" d="M43.9 3.9L44.5 2.9M46 5.5L46.9 3.9M48.1 7.2L49.4 4.9M50.2 8.8L51.8 5.9M52.2 10.4L54.3 6.9M54.3 12L56.7 7.8"/><path class="line" style="stroke-width:0.2" d="M17.4 -12.1L10.2 -13.6L12.5 -17.6Z"/><path class="fill-ink" d="M17.4 -12.1L10.2 -13.6L12.5 -17.6Z"/><text x="4.7" y="-15.5" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      by: ["a strong base:|which one is faster?", "một base mạnh:|chất nào nhanh hơn?"], ion: 0, gate: [3],
      out: [[62.9, '<path class="line" style="stroke-width:0.9" d="M38.1 26L47.2 10.3M47.2 10.3L56.2 -5.4M47.2 10.3L62.9 19.4M47.2 10.3L31.4 1.2M31.4 1.2L31.4 -16.9M31.4 -16.9L15.7 -26M15.7 -26L0 -16.9M0 -16.9L0 1.2M3.1 -15L3.1 -0.7M0 1.2L15.7 10.3M15.7 10.3L31.4 1.2"/>']],
      words: ["the cis bromide|is faster", "bromide cis|nhanh hơn"],
      why: ["In the cis bromide bromine stands upright, with a hydrogen atom exactly|opposite on each side. In the trans bromide it lies flat.", "Trong bromide cis, bromine đứng thẳng, và mỗi bên có một hydrogen|nằm đúng phía đối diện. Trong bromide trans, bromine nằm ngang."] },
    { ask: [[61.5, '<path class="line" style="stroke-width:0.9" d="M0 2L12.7 -5.3M12.7 -5.3L25.4 2M25.4 2L38.1 -5.3M38.1 -5.3L45.5 -1"/><text x="50.8" y="5.8" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="57.9" y="5.8" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>'], [38.1, '<path class="line" style="stroke-width:0.9" d="M0 12.6L12.7 5.3M12.7 5.3L12.7 -4.3M12.7 5.3L25.4 12.6M25.4 12.6L38.1 5.3"/><text x="12.7" y="-5.6" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="19.8" y="-5.6" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>'], [30.9, '<path class="line" style="stroke-width:0.9" d="M5.5 9L18.2 1.6M18.2 1.6L30.9 -5.7M18.2 1.6L25.6 14.3M18.2 1.6L13.8 -6"/><text x="10.9" y="-7.2" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="3.6" y="-7.2" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>']],
      by: ["an oxidant, with each|of the three", "một chất oxi hoá, với|từng chất trong ba chất"], ion: 0, gate: [0],
      out: [[68.4, '<path class="line" style="stroke-width:0.9" d="M0 12.4L14.3 4.1M14.3 4.1L28.6 12.4M28.6 12.4L42.9 4.1M44.3 4.1L44.3 -7M41.5 4.1L41.5 -7M42.9 4.1L51.5 9.1"/><text x="42.9" y="-8.6" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="57.2" y="16.2" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="64.6" y="16.2" text-anchor="middle" font-size="11.0" fill="#C30503">H</text>'], [42.9, '<path class="line" style="stroke-width:0.9" d="M0 -5.8L14.3 -14.1M14.3 -14.1L28.6 -5.8M28.6 -5.8L42.9 -14.1M27.2 -5.8L27.2 5.3M30 -5.8L30 5.3"/><text x="28.6" y="14.5" text-anchor="middle" font-size="11.0" fill="#C30503">O</text>']],
      words: ["and no|reaction", "và không|phản ứng"],
      why: ["The oxidant takes hydrogen from the carbon atom with the O−H group.|A primary one has two, a secondary one has one, a tertiary one has none.", "Chất oxi hoá lấy hydrogen ở nguyên tử carbon mang nhóm O−H.|Carbon bậc một có hai, bậc hai có một, bậc ba không có nguyên tử nào."] },
    { ask: [[73.9, '<path class="line" style="stroke-width:0.9" d="M73.9 3.9L62.2 5.9M62.2 5.9L66.3 17.1M62.2 5.9L62.2 -5.9M62.2 -5.9L52 -11.9M52 -11.9L41.7 -5.9M41.7 -5.9L31.4 -11.9M39.6 -4.8L31.5 -9.5M31.4 -11.9L31.4 -23.7M31.4 -11.9L21.2 -5.9M21.2 -5.9L16.2 -8.8M21.2 -5.9L21.2 5.9M23.2 -4.7L23.2 4.7M21.2 5.9L10.9 11.9M21.2 5.9L31.4 11.9M31.4 11.9L31.4 23.7M31.4 11.9L41.7 5.9M31.5 9.5L39.6 4.8M41.7 5.9L41.7 -5.9M41.7 5.9L46.6 8.8M57.3 8.8L62.2 5.9"/><text x="10.9" y="-8.1" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="3.6" y="-8.1" text-anchor="middle" font-size="11.0" fill="#C30503">H</text><text x="52" y="15.8" text-anchor="middle" font-size="11.0" fill="#C30503">O</text>']],
      by: ["a peroxyl radical,|in oil", "một gốc peroxyl,|trong dầu"], ion: 0, gate: [4],
      out: [],
      words: ["the hydrogen atom of the|O−H group moves", "nguyên tử hydrogen của|nhóm O−H chuyển đi"],
      why: ["The old O−H bond needs 323 kJ/mol, and the new one gives back 356 kJ/mol.|The radical that is left is spread out and tame.", "Liên kết O−H cũ cần 323 kJ/mol, và liên kết mới trả lại 356 kJ/mol.|Gốc tự do còn lại được trải rộng và hiền lành."] },
    { ask: [[112.7, '<path class="line" style="stroke-width:0.9" d="M96.7 2.5L82.6 -5.6M82.6 -5.6L63.1 5.6M63.1 5.6L43.6 -5.6M43.6 -5.6L24.2 5.6M24.2 5.6L11.3 -1.8"/><text x="102" y="9.4" text-anchor="middle" font-size="11.0" fill="#C30503">O</text><text x="109.1" y="9.4" text-anchor="middle" font-size="11.0" fill="#C30503">H</text><text x="4.7" y="-1.8" text-anchor="middle" font-size="11.0" fill="#691310">Br</text>']],
      by: ["a base", "một base"], ion: 0, gate: [1, 3],
      out: [[34.1, '<path class="line" style="stroke-width:0.9" d="M34.1 0L22.5 -16M22.5 -16L3.7 -9.9M3.7 -9.9L3.7 4.5M9.3 11.7L22.5 16M22.5 16L34.1 0"/><text x="3.7" y="13.8" text-anchor="middle" font-size="11.0" fill="#C30503">O</text>']],
      words: ["a ring from|one molecule", "một vòng từ|một phân tử"],
      why: ["The oxygen atom and the carbon atom with bromine sit in one chain.|The chain bends, and five atoms close a ring.", "Nguyên tử oxygen và carbon mang bromine nằm trong cùng một mạch.|Mạch uốn cong, và năm nguyên tử khép thành vòng."] }
  ];
  var GATES = { en: ["electrons", "places", "charges", "shape", "hill"], vi: ["electron", "vị trí", "điện tích", "hình dạng", "ngọn đồi"] };
  var WORDS = { en: ["Which gate decides?", "What comes out?", "Why?", " and "], vi: ["Cổng nào quyết định?", "Sản phẩm là gì?", "Vì sao?", " và "] };
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { card: ORDER[v.place - 1], say: "open" + v.open }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, k = CARDS[m.card - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], word = WORDS[vi ? "vi" : "en"], x;
      function text(x, y, words, size, fill, anchor) {
        var line = words.split("|"), high = size * 1.32;
        line.forEach(function (w, i) {
          out.push('<text class="lab" style="stroke:none;font-size:' + size + "px" + (fill ? ";fill:" + fill : "") + '" x="' + t.f2(x) + '" y="' + t.f2(y + 0.35 * size + high * (i - (line.length - 1) / 2)) + '" text-anchor="' + (anchor || "start") + '">' + w + "</text>");
        });
      }
      function put(d, x, y) { out.push('<g transform="translate(' + t.f2(x) + "," + y + ')">' + d[1] + "</g>"); return x + d[0]; }
      out.push('<rect fill="none" stroke="#9CA3AF" x="3" y="4" width="414" height="58" rx="5"/><circle cx="18" cy="33" r="9.5" fill="#0F6868" fill-opacity="0.12" stroke="#0F6868"/>');
      text(18, 33, String(m.card), 11, "#0F6868", "middle");
      x = 36;
      k.ask.forEach(function (d, i) { x = put(d, x, 33) + (k.ask.length > 2 ? 9 : 16); });
      text(236, 33, "+", 13, "", "middle");
      if (k.ion) put(k.ion[0], 247, 33); else text(247, 33, k.by[vi], 10.5);
      out.push('<path class="line" d="M382 33h18m-6 -3.5l6 3.5l-6 3.5"/>');
      text(408, 33, "?", 14, "#0F6868", "middle");
      // The three strips: the gate, the product, the reason.
      [[68, 28], [101, 66], [172, 44]].forEach(function (s, i) {
        var y = s[0] + s[1] / 2, open = v.open > i;
        out.push('<rect class="bg" style="stroke:#9CA3AF' + (open ? "" : ";stroke-dasharray:4 3") + '" x="3" y="' + s[0] + '" width="414" height="' + s[1] + '" rx="4"/>');
        if (!open) { out.push('<rect fill="#6B7280" fill-opacity="0.12" x="3" y="' + s[0] + '" width="414" height="' + s[1] + '" rx="4"/>'); text(210, y, word[i], 11, "", "middle"); return; }
        if (i === 0) {
          x = 210 - 45 * (k.gate.length - 1);
          k.gate.forEach(function (g, j) { text(x + 90 * j, y, (g + 1) + ". " + GATES[vi ? "vi" : "en"][g], 13, INKS[g], "middle"); });
        } else if (i === 1) {
          var wide = 0; k.out.forEach(function (d) { wide += d[0] + 20; });
          x = k.out.length ? Math.max(14, 150 - wide / 2) : 120;
          k.out.forEach(function (d) { x = put(d, x, y) + 20; });
          text(k.out.length ? Math.max(x, 262) : x, y, k.words[vi], 11);
        } else text(14, y, k.why[vi], k.why[vi].split("|").some(function (w) { return w.length > 76; }) ? 9.9 : 10.5);
      });
      return out.join("");
    },
  };
})());
