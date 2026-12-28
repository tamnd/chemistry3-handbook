---
title: Đường ranh giới đi qua đâu?
source: content/T3-green-chemistry/10-life-cycle-assessment/02-where-does-the-line-go.md
source_hash: f846ac6f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà máy mua mọi thứ đã làm sẵn thì có một cái sân sạch. Cái bẩn nằm trong sân của người khác. Vậy cánh cửa thứ hai là câu hỏi về một nét bút chì: những cái sân nào thuộc về sản phẩm này?

## Nôi, cổng và mộ {#sec:lca-cradle}

Bạn biết đường chấm từ những trang đầu của T1. Mọi thứ đi qua nó thì được tính, và mọi thứ ở bên ngoài thì không (@def:pla-control-volume). Ở đó, đường ấy đi quanh một cái bình hay một nhà máy (@sec:pla-kettle). Bây giờ nó đi quanh một *cuộc đời*.

::: figure fig:lca-cradle-gate {fig=t3-10-cradle-gate-grave width=1}
Một chuỗi và ba đường. Đường nhỏ là hàng rào của một nhà máy. Những đường lớn đi theo chiếc áo, đến cửa hàng hoặc đến thùng rác.
:::

Ba đường ấy có tên. *Từ cổng đến cổng* là một nhà máy. *Từ nôi đến cổng* bắt đầu trong lòng đất hay trên cánh đồng và kết thúc khi sản phẩm rời cửa hàng hoặc nhà máy. *Từ nôi đến mộ* đi tiếp cho đến hết đời của nó.

::: definition def:lca-system-boundary (Ranh giới hệ thống) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Ranh giới hệ thống** của một bảng cân đối là đường nói rằng những quá trình nào thuộc về nó. Cái gì đi qua đường ấy, từ thiên nhiên vào hay ra thiên nhiên, thì được tính. Cái gì nằm ngoài thì được gọi tên, kèm một lí do.
:::

Với chiếc áo, con số thứ nhất là 3,35 kg, từ cánh đồng đến cửa hàng, và con số thứ hai là 4,26 kg, với năm mươi lần giặt, năm mươi lượt máy sấy và bãi chôn lấp. Một cửa hàng in con số thứ nhất thì không nói dối. Nhưng khi đặt cạnh một chiếc áo không bao giờ cần máy sấy, chỉ đường thứ hai mới công bằng.

Vậy đường nào là đường đúng? Đường để cho mọi thứ khác nhau *được khác nhau*. Khi hai chiếc áo giặt theo cùng một cách, việc giặt cộng cùng một con số vào cả hai. Bạn được bỏ nó ra khỏi một phép so sánh, và bạn phải nói ra điều đó. Khi một trong hai chiếc khô nhanh gấp đôi, bạn không được bỏ.

## Một kilôoát giờ với ba đường ranh giới {#sec:lca-kilowatt-hour}

Đường ranh giới cũng nấp trong những con số nhỏ. Bao nhiêu carbon dioxide thuộc về một kilôoát giờ từ ổ cắm nhà bạn? Bảng của chính phủ Vương quốc Anh cho năm 2025 có hàng cho ba câu trả lời [@ukfactors2025].

| Đường ranh giới đi quanh | kg cho 1 kWh ở ổ cắm |
| ------------------------------------------------ | ---: |
| ống khói của các nhà máy điện | 0,177 |
| thêm phần mất trên đường qua lưới điện | 0,196 |
| thêm việc khai thác và chở nhiên liệu | 0,245 |

Con số thứ ba lớn hơn con số thứ nhất 39 phần trăm. Cả ba đứng trong một bảng, ngay ngắn và có tên. Nhưng một hãng muốn có con số nhỏ sẽ tìm ra hàng đầu, và một người đọc không tìm đường ranh giới sẽ tin nó. Trong chương này chúng tôi dùng hàng đầu, vì phần lớn báo cáo làm như vậy. Hãy nhớ rằng vì thế mọi phép tính về điện của chúng tôi đều nhỏ hơn thực tế một chút.

## Những gì người ta cố ý bỏ ra {#sec:lca-cut-off}

Máy giặt làm bằng thép. Nhà máy thép có một văn phòng, văn phòng có một máy pha cà phê, và máy pha cà phê đến bằng xe tải. Bạn có phải tính cái đó không? Nếu có, bạn sẽ không bao giờ xong. Nếu không, bạn cần một quy tắc, và quy tắc phải đứng trên trang giấy *trước* kết quả.

Một quy tắc thường gặp là cắt theo khối lượng: cái gì chiếm chưa đến một phần trăm của tất cả những thứ đi vào thì bỏ ra.

::: figure fig:lca-cut-off {fig=t3-10-what-is-cut-off width=1}
Bốn mươi thứ đi vào do chúng tôi đặt ra, xếp theo độ lớn, trên một thang mà mỗi bậc cao hơn là gấp mười lần. Nhát cắt ở một phần trăm bỏ ra 26 thứ. Cộng lại chúng là 4,4 phần trăm khối lượng. Một thứ trong đó đáng ra phải ở lại.
:::

::: example ex:lca-the-small-one (Nhỏ quá, khỏi tính)
Một quy trình nhận vào 100 kg vật liệu. Mỗi kilôgam trong đó được tính 2 kg carbon dioxide, vậy là 200 kg. Trong những thứ đi vào có một thứ rất ít, một khí làm lạnh tên là HFC-134a. Chỉ 20 g của nó rò ra, tức 0,02 phần trăm khối lượng. Nhát cắt ở một phần trăm bỏ nó ra ngoài. Như vậy có công bằng không?

*Phép tính.* Một kilôgam khí này làm mặt đất ấm lên bằng 1300 kg carbon dioxide, tính trên một trăm năm [@ukfactors2025]. Vậy chỗ rò được tính là $0{,}020 \times 1300 = 26$ kg.

*Phần của nó.* $26/(200 + 26) = 12$ phần trăm.

*Nhìn lại.* Theo khối lượng nó là thứ nhỏ nhất trong những thứ nhỏ, còn theo khí hậu nó là một phần tám của tất cả. Cắt theo khối lượng chỉ công bằng khi mọi thứ đi vào cùng một loại. Vì thế người cẩn thận cắt hai lần, theo khối lượng và theo khí hậu, rồi hỏi thêm một câu: trong danh sách có gì độc, hiếm hay mạnh không?
:::

## Hai sản phẩm và một hàng rào {#sec:lca-two-products}

Còn một đường nữa chạy ở *bên trong* nhà máy. Một xưởng cưa làm ra 8 kg ván và 2 kg vụn gỗ, và 10 kg carbon dioxide thuộc về cả hai. (Các con số do chúng tôi đặt ra.) Bao nhiêu thuộc về ván?

Bạn có thể chia theo khối lượng: ván nhận 8,0 kg. Bạn có thể chia theo tiền: khi một kilôgam ván bán được gấp mười lần một kilôgam vụn gỗ, ván nhận 9,8 kg. Hoặc bạn không chia gì cả. Bạn làm đơn vị lớn hơn, "8 kg ván *và* 2 kg vụn gỗ", rồi thêm vào sản phẩm kia một thứ làm được việc của vụn gỗ.

Không phép đo nào nói cho bạn biết cách nào đúng, vì carbon dioxide không mang tên ai. Đó là câu hỏi của Chương 3 về thứ muối có giá (@sec:cta-same-salt), với khí thay cho muối. Cách thứ ba tránh được cuộc cãi vã, và nó tốn công nhất.

## Bốn phần {#sec:lca-four-parts}

Những gì chúng ta làm đến đây có một cái tên và một thứ tự mà mọi người đã thống nhất. **Đánh giá vòng đời** là một bảng cân đối cho cả cuộc đời của một sản phẩm hay một công việc, từ nguyên liệu thô đến lúc kết thúc, gồm bốn phần [@epalca2006; @rebitzer2004].

::: figure fig:lca-four-parts {fig=t3-10-four-parts width=1}
Bốn phần. Các mũi tên tím đi ngược lại. Không ai đi qua bức hình này một lần từ trên xuống dưới.
:::

1. *Mục đích và đường ranh giới.* Ai hỏi, và để làm gì? Đơn vị là gì, và đường ranh giới đi qua đâu?
2. *Bảng các dòng.* Mỗi quá trình nhận vào những gì, và cho ra những gì? Đây là Mục 10.3.
3. *Tác động.* Các dòng ấy làm gì với khí hậu, với nước và với đất? Đây là Mục 10.4.
4. *Đọc kết quả.* Con số nào quyết định? Chỗ nào yếu? Rồi bạn quay lại và sửa. Đây là Mục 10.5.

Hai tiêu chuẩn quốc tế mô tả các phần này, ISO 14040 và ISO 14044. Phải trả tiền mới có chúng, và chúng tôi chưa đọc. Chúng tôi đi theo một bản báo cáo của cơ quan môi trường của Hoa Kỳ, có cùng bốn phần ấy [@epalca2006]. Bản báo cáo ấy cũng nói một bảng cân đối như thế không làm được gì. Nó không cho bạn biết sản phẩm nào rẻ nhất, và cũng không cho biết cái nào dùng tốt nhất.

::: figure fig:lca-check-inside {fig=t3-10-check-inside-or-outside width=1}
Một lò bánh mì. Công việc là một nghìn ổ bánh ở cửa. Thứ nào trong sáu thứ nằm bên trong đường ranh giới?
:::

::: check chk:lca-inside (Tự kiểm tra)
1. Hãy nhìn @fig:lca-check-inside. Với mỗi chữ cái, hãy nói trong hay ngoài, và cho lí do bằng một câu.
2. Ở chữ cái nào thì hai người cẩn thận trả lời khác nhau? Họ nên làm gì?
3. Một hãng bán ô tô điện in rằng: "không có carbon dioxide trên đường". Đường ranh giới của họ đi qua đâu? Bạn sẽ yêu cầu họ vẽ đường nào?
:::
