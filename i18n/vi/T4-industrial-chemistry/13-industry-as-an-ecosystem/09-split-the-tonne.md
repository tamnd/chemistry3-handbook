---
title: Tách một tấn ra
source: content/T4-industrial-chemistry/13-industry-as-an-ecosystem/09-split-the-tonne.md
source_hash: fd172e65
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số được một chương trình tính từ bộ dữ liệu và từ các khung của những chương trước.

"Sản phẩm của chúng tôi không có carbon." "Dùng điện thì lúc nào cũng tốt hơn." "Còn tuỳ từng nước." Bây giờ bạn thử được những câu như thế với một tờ giấy.

::: lab lab:twn-split-the-tonne (Phương trình, lửa hay ổ cắm?) {kind=data data=T4/grid-carbon}

**Hãy đoán trước.** Trong bảng dưới đây có năm cách làm ra một tấn của một thứ gì đó. Hãy lấy điện của cả thế giới. Cách nào thải ra nhiều carbon dioxide (cacbon đioxit) nhất? Còn ở Na Uy thì cách nào?

**Những gì đã biết.** Hai cột đầu tính bằng tấn carbon dioxide cho một tấn sản phẩm, và cột thứ ba tính bằng megaoát giờ. Chúng đến từ các mục của chương này. Chúng tôi đã bỏ qua những lượng điện nhỏ, chẳng hạn cho máy bơm.

| Một tấn | Phương trình | Lửa | Điện, MWh |
| --- | --: | --: | --: |
| vôi sống, lò dùng lửa | 0,78 | 0,21 | 0 |
| vôi sống, lò dùng dây nung điện | 0,78 | 0 | 0,88 |
| ammonia (amoniac), từ khí thiên nhiên | 1,13 | 0,41 | 0 |
| ammonia, từ nước | 0 | 0 | 8,88 |
| chlorine (clo) | 0 | 0 | 2,82 |

Bộ dữ liệu có lượng carbon dioxide của một kilôoát giờ cho mười ba nước và cho thế giới, từ 2000 đến 2025 [@owidcarbonintensity2026]. Đây là những dòng bạn cần, tính bằng g:

| | 2000 | 2010 | 2018 | 2019 | 2022 | 2023 | 2025 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Na Uy | 26 | 43 | 33 | 33 | 30 | 30 | 28 |
| Đan Mạch | 628 | 540 | 297 | 204 | 204 | 152 | 114 |
| Thế giới | 527 | 544 | 519 | 506 | 490 | 483 | 458 |
| Ấn Độ | 740 | 739 | 738 | 723 | 706 | 713 | 670 |

**Hãy tính.**

1. Cho năm 2025, tính phần thứ ba, phần của *ổ cắm*, cho cả năm cách ở Na Uy, trên thế giới và ở Ấn Độ. Một gam cho một kilôoát giờ là một kilôgam cho một megaoát giờ.
2. Cộng ba phần lại. Lập một bảng có năm dòng và ba cột.
3. Ở bao nhiêu gam thì dây nung điện của lò vôi thắng ngọn lửa? Và nước của nhà máy ammonia thắng khí thiên nhiên?
4. Hãy nhìn Đan Mạch. Trong bảng, vào năm nào nước này lần đầu xuống dưới mỗi giới hạn trong hai giới hạn ấy?

**Bây giờ hãy xét.** Trong ba câu ở đầu trang, câu nào đúng? Với mỗi câu không đúng, hãy viết một câu tốt hơn.
:::

## Bạn nên tìm thấy gì {#sec:twn-tonne-found}

Hãy che phần này lại cho đến khi bảng của bạn đã đầy.

| Một tấn, 2025 | Na Uy | Thế giới | Ấn Độ |
| --- | --: | --: | --: |
| vôi sống, lửa | 0,99 | 0,99 | 0,99 |
| vôi sống, dây nung điện | 0,81 | 1,19 | 1,38 |
| ammonia, khí thiên nhiên | 1,54 | 1,54 | 1,54 |
| ammonia, nước | 0,25 | 4,07 | 5,95 |
| chlorine | 0,08 | 1,29 | 1,89 |

Với điện của thế giới, ammonia từ nước là cách tệ nhất trong năm cách, và tệ hơn rất xa. Ở Na Uy nó đứng thứ hai từ trên xuống. Không dòng nào khác xê dịch nhiều đến thế, vì không cách nào khác cần nhiều điện đến thế.

Chữ số cuối của bạn có thể lệch một đơn vị, vì bảng thứ nhất đã được làm tròn.

*Các giới hạn.* Dây nung điện tiết kiệm 0,21 t và cần 0,88 MWh. Vậy nó thắng khi ở dưới $206/0{,}883 = 233$ g. Nhà máy ammonia đổi bên ở 173 g, theo @eq:twn-even. Trong bảng, Đan Mạch ở dưới giới hạn thứ nhất từ năm 2019, và dưới giới hạn thứ hai từ năm 2023. Bộ dữ liệu đầy đủ cũng nói thế: 2018 là năm cuối cùng ở trên 233 g, và 2022 là năm cuối cùng ở trên 173.

Hãy nhìn dây nung điện ở Na Uy một lần nữa. Với dòng điện sạch nhất trong bảng, vôi vẫn thải ra 0,81 t, và 0,78 trong đó là của đá. Dòng ấy không bao giờ đến gần số không được, nếu không có cách thứ ba của @sec:twn-three-ways.

*Ba câu nói.* Câu thứ nhất thì không xét được nếu không có một nơi và một năm. Câu thứ hai sai. Câu thứ ba đúng, nhưng lười. Một câu tốt hơn là: "Điều đó tuỳ vào số gam cho một kilôoát giờ, và giới hạn cho sản phẩm này là chừng này."

## Không thành công? {#sec:twn-tonne-trouble}

- *Các con số của bạn lớn hơn một nghìn lần.* 458 g cho một kilôoát giờ là 458 kg cho một megaoát giờ, và đó là 0,458 t.
- *Ammonia từ nước bằng không.* Bạn mới nhìn hai cột đầu. Ổ cắm là cột thứ ba.
- *Bạn được 0,60 cho vôi ở Na Uy.* Bạn đã lấy dây nung điện và quên mất đá.

## Thay đổi một điều {#sec:twn-tonne-change}

Lò dùng dây nung điện được xây năm 2025 và chạy bốn mươi năm. Vào năm bắt đầu, nó dùng lưới điện của thế giới, và mỗi năm lưới điện sạch thêm 9 g. Vào năm nào thì dây nung điện bắt đầu thắng? Điều này nói gì về câu hỏi nên xây khi nào?
