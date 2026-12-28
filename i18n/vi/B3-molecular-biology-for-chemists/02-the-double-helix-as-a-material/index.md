---
title: Chuỗi xoắn kép như một vật liệu
source: content/B3-molecular-biology-for-chemists/02-the-double-helix-as-a-material/index.md
source_hash: 197106b6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một ít DNA và cho vào nước tinh khiết. Đừng thêm gì cả. Bây giờ làm ấm hai cái cốc, cốc này và một cốc khác đựng nước biển. Trong nước biển, hai mạch ở lại bên nhau cho đến khi nước nóng. Trong nước tinh khiết, chúng rời nhau từ trước đó rất lâu. Muối không dán chúng lại. Nó hoàn toàn không nằm giữa hai mạch. *Vậy vì sao nước tinh khiết làm DNA yếu đi?*

::: figure fig:dhm-opening {fig=b3-02-opening-water-and-brine width=1}
Cùng hai mươi cặp trong nhiều muối và trong ít muối. Một nửa số chuỗi xoắn đã mở ở 73 °C trong cốc thứ nhất và ở 49 °C trong cốc thứ hai. Tính theo các quy tắc của chương này.
:::

Hai mươi chữ trong hình là một mẩu của gen insulin, AGCCTTTGTGAACCAACACC. Bạn sẽ gặp lại chúng, vì đến Chương 12 chúng trở thành một công cụ. Ở đây chúng là một mẩu *vật liệu*, như một sợi thừng hay một tấm thép. Bạn có thể hỏi về nó những điều một kĩ sư vẫn hỏi. Cái gì giữ nó lại? Nó chịu thua ở đâu trước? Nó cứng đến mức nào, và điều gì làm nó yếu đi? Câu trả lời nào cũng phụ thuộc vào các chữ, nhưng chưa ai đọc chúng.

::: figure fig:dhm-three-views {fig=b3-02-three-views-melting width=1}
Sự nóng chảy theo ba cách nhìn. Mắt không thấy gì, vì cái cốc vẫn trong. Các phân tử rời nhau, từ hai đầu và từ những chỗ yếu. Trên giấy, đó là một đường cong: phần ánh sáng 260 nm mà cái cốc hấp thụ.
:::

Tập B1 đã cho thấy cặp base, cái rãnh và sự nóng chảy của một chuỗi xoắn ngắn (@sec:dna-melt). Chúng ta bắt đầu từ chỗ tập ấy dừng lại. Trong chương này không ai làm nóng chảy DNA cả. Các đường cong là đo được hoặc tính ra, và lần nào chúng tôi cũng nói rõ là loại nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được *xếp chồng* là gì, và người ta đã đo riêng nó, tách khỏi sự ghép đôi, bằng cách nào;
- hiệu chỉnh một nhiệt độ nóng chảy theo lượng muối trong nước;
- đánh dấu những chỗ mà một chuỗi xoắn dài mở ra trước;
- đổi một hiệu của năng lượng Gibbs thành một tỉ lệ lỗi, và nói được riêng sự ghép đôi thì không làm nổi điều gì;
- nói được một sợi cứng trở thành một búi mềm ra sao, và ước lượng búi ấy lớn chừng nào.

## Bạn đã sẵn sàng chưa?

1. Một cặp A với T có bao nhiêu liên kết hydrogen, và một cặp G với C có bao nhiêu?
2. Một phản ứng có $\Delta H^\circ = -100$ kJ/mol và $\Delta S^\circ = -300$ J/(mol K). Ở 37 °C, $\Delta G^\circ$ bằng bao nhiêu?
3. Ở 37 °C, một cân bằng tốt lên 5,9 kJ/mol. Hằng số của nó tăng lên bao nhiêu lần?
4. Trong nước có muối, gần một ion âm có nhiều ion dương hơn ion âm. Ta gọi điều đó là gì?

Câu trả lời như sau. Ở câu 1, đó là hai và ba (@sec:dna-opposite). Ở câu 2, đó là $-100 + 310{,}15 \times 0{,}300 = -7$ kJ/mol (@eq:why-gibbs). Ở câu 3, đó là mười lần, vì $RT\ln 10$ bằng 5,94 kJ/mol ở nhiệt độ này (@eq:far-gibbs-constant). Ở câu 4, đó là [[ionic-atmosphere>|khí quyển ion]], hay *đám mây*. Độ dày của nó là [[debye-length>]] (@def:com-debye-length).

::: remark rem:dhm-cloud (Đám mây trong ba câu)
Trong nước muối, quanh mỗi ion có một đám mây lỏng lẻo mang điện tích trái dấu. Đứng ngoài đám mây, bạn cảm thấy ion ấy ít hơn. Nhiều muối hơn thì đám mây mỏng đi: ở 25 °C trong nước, độ dày của nó là $0{,}304\ \text{nm}/\sqrt{I}$, trong đó $I$ là lực ion, và với muối ăn thì $I$ là nồng độ tính bằng mol/L.
:::

## Dự đoán

Hãy nhìn lại chuỗi xoắn có hai mươi cặp. Có người dựng nó với *một cặp sai* ở giữa: một chữ G đứng đối diện với một chữ T. Mười chín cặp kia đều đúng. Nhiệt độ nóng chảy hạ xuống bao nhiêu: khoảng 0,1; 1; 5 hay 50 độ? Hãy viết ra con số của bạn kèm một lí do. @sec:dhm-one-wrong-of-twenty có câu trả lời.
