---
title: Làm trơn, hay đo lâu hơn
source: content/A3-instrumental-analysis/02-noise/05-smooth-or-measure-longer.md
source_hash: 619c68cb
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cái nút có hình sóng {#sec:noi-smooth}

Chương trình của máy nào cũng có một cái nút làm cho đường ghi trơn đi. Bạn bấm nút, và lớp lông tơ biến mất. Không tốn thêm phút nào, không có thêm photon nào. Nhiễu đi đâu?

Bộ lọc đơn giản nhất là trung bình trượt. Chương trình lấy một cửa sổ, chẳng hạn gồm chín điểm cạnh nhau, tính trung bình của chúng và ghi vào điểm giữa. Rồi nó dời cửa sổ đi một điểm và làm lại. Nhiễu giảm $\sqrt{9} = 3$ lần, y như với chín số đọc. Nhưng đây không phải là chín số đọc của *cùng một* thứ. Ở bên cạnh đỉnh của một pic, đường cong thấp hơn ở đỉnh. Cửa sổ kéo cả những điểm thấp ấy vào trung bình, và thế là pic lùn đi (@fig:noi-smooth).

::: figure fig:noi-smooth {fig=a3-02-smoothing-eats-a-peak width=1}

Một pic hẹp trên một đường run, và các cửa sổ 3, 9 và 27 điểm làm nó thành ra sao. Chiều cao thật là 100. Ở nửa chiều cao, pic rộng 9,4 điểm. Số liệu mô phỏng.

:::

| Cửa sổ, số điểm | Nhiễu được chia cho | Chiều cao còn lại |
| ---: | ---: | ---: |
| 1 | 1,0 | 100 % |
| 3 | 1,7 | 98 % |
| 5 | 2,2 | 94 % |
| 9 | 3,0 | 83 % |
| 27 | 5,2 | 37 % |

(Cho một pic hình chuông rộng 9,4 điểm ở nửa chiều cao.)

Hãy nhìn dòng cuối. Màn hình cho thấy một ngọn đồi tròn trịa và êm ả. Nó thấp đi mất hai phần ba, và trong hình không có gì nói ra điều đó. Một đường trơn trông chẳng có vẻ gì đáng ngờ.

*Vậy bộ lọc có vô ích không?* Nó giúp bạn *tìm ra* một pic: với chín điểm, tỉ số chiều cao trên nhiễu tốt gấp 2,5 lần lúc trước. Nó làm hại bạn khi bạn muốn biết pic *cao* bao nhiêu. Ba quy tắc giữ cho bạn an toàn:

- Giữ cửa sổ dưới một nửa bề rộng của pic hẹp nhất. Khi đó chiều cao mất nhiều nhất khoảng 6 phần trăm.
- Làm với các chất chuẩn đúng như làm với mẫu. Khi đó cả hai mất cùng một phần.
- Giữ lại bản ghi gốc, và ghi rõ bộ lọc đã làm gì.

*Diện tích* của pic thì không bị thiệt. Bộ lọc lấy đi bao nhiêu ở đỉnh thì đặt xuống hai bên bấy nhiêu. Đây là thêm một lí do để đo diện tích, như tập F5 vẫn làm.

## Không có ánh sáng mới {#sec:noi-no-new-light}

Làm trơn và đo lâu hơn đều là lấy trung bình. Khác nhau ở đâu?

Nếu bạn đo lâu gấp bốn thì có số photon gấp bốn đi vào. Nếu bạn làm trơn trên bốn điểm thì vẫn những photon ấy được chia lại theo cách khác. Bạn mua đường êm ả bằng con mắt nhìn những thứ hẹp. Có khi đó là một món hời, vì một dải rộng không có chi tiết nào hẹp. Nhưng *làm trơn không đem lại ánh sáng mới*.

Còn một cái giá thứ hai. Sau khi lọc, các điểm cạnh nhau biết nhau. Bây giờ nếu bạn lấy mười điểm cạnh nhau trên đường trơn và tính độ lệch chuẩn của chúng, bạn được một con số nhỏ và êm tai. Nó không nói gì về mẫu của bạn cả.

## Bật sáng, tắt sáng {#sec:noi-chop}

Nhiễu chậm và sự trôi mạnh nhất ở nơi mọi thứ đều chậm. Vậy sao lại đo ở đó? Hãy đặt một cái bánh xe có lỗ vào chùm sáng. Nó quay, và ánh sáng bật rồi tắt vài trăm lần mỗi giây (@fig:noi-chop). Bây giờ tín hiệu không còn là một mức cao nữa. Nó là một *sự thay đổi*, cùng nhịp với bánh xe. Chương trình cộng mọi số đọc lúc có sáng và trừ mọi số đọc lúc tắt sáng.

::: figure fig:noi-chop {fig=a3-02-chopped-light width=1}

Trên: đầu dò thấy ánh sáng bật rồi tắt, trên một nền trôi lang thang. Dưới: hiệu của mỗi số đọc lúc "sáng" và trung bình của hai số đọc lúc "tắt" bên cạnh. Phần trôi lang thang đã biến mất, chỉ còn lại nhiễu nhanh hơn bánh xe. Số liệu mô phỏng.

:::

Bạn đã biết mẹo này. Đó là mẫu trắng, mẫu, mẫu trắng, vài trăm lần mỗi giây. Thứ gì chậm hơn bánh xe đều mất đi: sự trôi, nhiễu nhấp nháy, cả ngọn đèn của căn phòng nếu nó không dao động cùng nhịp. Trong hình @fig:noi-by-frequency, tín hiệu đã được dời từ con dốc đứng bên trái sang cái sàn bằng phẳng bên phải [@wikipediaflickernoise2026]. Bộ khuếch đại chỉ tính những gì thay đổi cùng nhịp gọi là [bộ khuếch đại khoá pha]{.idx} [@wikipedialockin2026].

Thứ ở lại là nhiễu của việc đếm. Trong nó có mọi tần số, và không bánh xe nào bỏ nó lại phía sau được. Bánh xe quay nhanh hay chậm thì trên mái vẫn có mưa.

## Làm gì, theo thứ tự nào {#sec:noi-order}

Bạn đã gặp nhiều mẹo. Đây là các mẹo ấy, xếp theo thứ tự nên thử.

1. **Nhìn vào bản ghi,** theo thứ tự thời gian. Đó là lông tơ, là sóng hay là một đường đi về một phía?
2. **Thêm ánh sáng,** hoặc thêm mẫu. Chỉ có cách này nâng được tín hiệu lên khỏi cơn mưa.
3. **Một mẫu trắng ở gần mẫu:** trước và sau, hoặc bên cạnh, trong chùm sáng thứ hai.
4. **Đo lặp,** đến số lần tốt nhất, rồi đọc một mẫu trắng mới.
5. **Một dải hẹp hoặc một bộ lọc,** chừng nào không có chi tiết hẹp nào bị mất.

Bước 2 và bước 4 trông giống nhau, nhưng không phải thế. Giả sử một đầu dò nhận được 100 electron mỗi giây từ ánh sáng và 900 từ bóng tối. Trong mười giây, đó là tín hiệu 1000 trên nền nhiễu $\sqrt{10\,000} = 100$, nên $S/N = 10$. *Thời gian* gấp đôi cho $S/N = 14$. *Ánh sáng* gấp đôi cho $2000/\sqrt{11\,000} = 19$. Nếu dòng tối là kẻ địch thì thêm một photon đáng giá hơn thêm một giây. Khi không có dòng tối, hai cách đáng giá như nhau.
