---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/04-replication/exercises.md
source_hash: 17c3bf95
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi tế bào, mẫu và enzyme không có nguồn đều do chúng tôi tự đặt ra cho trang này. Hãy lấy 4,64 triệu cặp cho *E. coli*, 1000 chữ trong một giây cho một cái chạc, và 10,5 cặp cho một vòng xoắn.

## Những bước đầu tiên

::: exercise exr:rpl-five-doublings {level=1 kind=computation}
Các tế bào có DNA nặng lớn lên trong thức ăn nhẹ. Tất cả phân chia đều bước với nhau.

1. Sau năm lần nhân đôi, phần nào của DNA nằm ở dải giữa?
2. Sau bao nhiêu lần nhân đôi thì phần ấy lần đầu tiên xuống dưới một phần trăm?
3. Sau mười lần nhân đôi có bao nhiêu mạch nặng, nếu lúc bắt đầu có 1000 chuỗi xoắn nặng?
4. Một mẫu có 12,5 phần trăm ở dải giữa. Nó đã qua bao nhiêu thế hệ?
:::

::: exercise exr:rpl-wrong-fork {level=1 kind=context views=true}
::: figure fig:rpl-problem-fork {fig=b3-04-problem-wrong-fork width=1}
Một cái chạc đi về bên phải, lấy từ một tấm áp phích. Có một điều sai.
:::

1. Mạch mới nào trong @fig:rpl-problem-fork không thể có như thế? Hãy nói điều đó với mấy chữ "đầu 3′".
2. Hãy vẽ làn phía dưới cho đúng, với hai đoạn, các đoạn mồi của chúng và mọi đầu mạch.
3. Một enzyme sẽ phải làm gì để tạo ra mạch như trên tấm áp phích?
:::

::: exercise exr:rpl-seams {level=1 kind=computation}
1. Một bản chép của *E. coli* được làm với các đoạn 1500 chữ. Nó có bao nhiêu mối nối?
2. Nhiễm sắc thể 11 của người có khoảng 135 triệu cặp [@wikipediachromosome112026]. Với các đoạn 150 chữ thì có bao nhiêu mối nối?
3. Trong một triệu mối nối có một mối để hở. Bao nhiêu bản chép của nhiễm sắc thể 11 có một mối nối hở?
4. Vì sao mạch dẫn đầu hầu như không có mối nối?
:::

::: exercise exr:rpl-after-two-tests {level=1 kind=computation}
Hãy lấy $10^{-5}$ cho cái túi, $10^{-2}$ cho lần nhìn thứ hai và $10^{-3}$ cho sự sửa cặp base sai.

1. Sau hai lần kiểm tra đầu, còn lại tỉ lệ lỗi nào?
2. Một tế bào người chép 6,2 tỉ cặp. Sau mỗi lần trong ba lần kiểm tra còn bao nhiêu chữ sai?
3. Gen của insulin có 1431 cặp. Lúc cuối, cứ bao nhiêu bản chép của gen này thì bạn chờ đợi một lỗi?
4. Nếu chỉ được có một lần kiểm tra, bạn sẽ giữ lần nào? Vì sao với các con số này thì câu trả lời lại dễ?
:::

## Hai ý cùng một lúc

::: exercise exr:rpl-if-mixed {level=2 kind=context views=true}
Giả sử phương án *trộn* là thật, và các mẩu cũ và mới lúc nào cũng trải đều.

1. Dải đứng ở đâu sau 1, 2, 3 và 4 lần nhân đôi? Hãy cho nó thành một phần của đường đi từ nhẹ đến nặng.
2. Hãy vẽ năm cái ống, từ 0 đến 4 lần nhân đôi, bên cạnh các ống của phương án *nửa*.
3. Sau bao nhiêu lần nhân đôi thì hai phương án bắt đầu khác nhau?
4. Có người làm nóng DNA sau một lần nhân đôi để hai mạch của nó rời nhau, rồi quay các mạch đơn. Bây giờ mỗi phương án báo trước điều gì? Vì sao phép thử này mạnh hơn phép thử thứ nhất?
:::

::: exercise exr:rpl-heavy-carbon {level=2 kind=computation}
Có người lên kế hoạch làm lại thí nghiệm, với ¹³C *và* ¹⁵N trong thức ăn. Một cặp A và T có 20 nguyên tử carbon, một cặp G và C có 19. Mỗi ¹³C nặng hơn 1,003 g/mol. Hãy lấy 51 phần trăm G và C, và 882 g/mol cho một cặp cùng với caesium của nó.

1. Trung bình một cặp có bao nhiêu nguyên tử carbon?
2. Bây giờ một cặp nặng hơn bao nhiêu, tính bằng g/mol và bằng phần trăm?
3. Khối lượng riêng thay đổi bao nhiêu, nếu DNA nhẹ có $\qty{1.71}{g/cm^3}$?
4. Các dải cách nhau xa hơn bao nhiêu lần so với khi chỉ có nitơ? Cái giá của việc này là gì?
:::

::: exercise exr:rpl-wide-pocket {level=2 kind=context}
Do một thay đổi trong gen của nó, một polymerase có một cái túi hơi rộng quá.

1. Vì sao bây giờ nó mắc nhiều lỗi hơn, dù không liên kết hydrogen nào thay đổi?
2. Nó chậm đi hay nhanh lên? Hãy cho một lí do cho mỗi khả năng.
3. Có những enzyme của tế bào vốn có cái túi rộng như thế. Chúng chép một khuôn có một chữ bị tổn thương, nơi mà enzyme thường dùng đứng yên [@fijalkowska2012]. Vì sao chúng chỉ gắn vài chữ rồi rời đi là một phương án tốt?
4. Người ta đưa cho cả hai enzyme một chữ không có liên kết hydrogen nhưng có hình dạng của T. Enzyme nào tận dụng hình dạng tốt hơn?
:::

::: exercise exr:rpl-why-rna {level=2 kind=context}
Các đoạn mồi trong tế bào là RNA, và tất cả đều bị lấy ra. Trông như một con đường vòng.

1. Chữ đầu tiên của một đoạn mồi không có hàng xóm nào ở phía 5′ giữ nó đúng chỗ. Điều này có nghĩa gì cho số lỗi của nó?
2. Việc các chữ đầu tiên thuộc một loại khác với phần còn lại giúp ích như thế nào?
3. Hãy nêu nguyên tử mà nhờ nó một enzyme phân biệt được một chữ RNA với một chữ DNA (@sec:dna-rna-breaks).
4. Trong một nhiễm sắc thể dài không phải là cái vòng, đoạn mồi cuối cùng nằm ngay ở mút của một mạch. Khi lấy nó ra thì có rắc rối gì?
:::

::: exercise exr:rpl-poor-food {level=2 kind=data}
Một nhóm đã đo số đột biến mới ở *E. coli* cho một cặp và một lần chép, theo đơn vị $10^{-8}$ [@niccum2018].

| Tế bào | Thức ăn | $\mu / 10^{-8}$ |
| --- | --- | ---: |
| đủ các lần kiểm tra | giàu | 0,021 |
| không sửa cặp base sai | giàu | 2,4 |
| không có lần nhìn thứ hai | giàu | 84 |
| không có lần nhìn thứ hai | nghèo | 15 |

1. Với thức ăn giàu, khi không có lần nhìn thứ hai thì số đột biến gấp bao nhiêu lần?
2. Ở mỗi hàng, một bản chép 4,64 triệu cặp có bao nhiêu lỗi?
3. Với thức ăn nghèo, các tế bào lớn chậm. Các tế bào của hàng cuối có ít lỗi hơn hàng ngay trên nó bao nhiêu lần?
4. Lần kiểm tra nào trong ba lần có thể làm việc tốt hơn trong một tế bào chậm? Hãy cho một lí do, và một phép đo có thể kiểm tra lí do ấy.
:::

::: exercise exr:rpl-turning {level=2 kind=computation}
1. Phía trước cái chạc, chuỗi xoắn quay bao nhiêu vòng trong một phút? Hãy so với động cơ của một chiếc ô tô, quay khoảng 3000 vòng.
2. Trong một lần chép, bao nhiêu vòng xoắn bị lấy ra khỏi cả cái vòng?
3. Nếu không enzyme nào lấy các vòng xoắn đi và tất cả ở lại trong DNA phía trước cái chạc thì sau vài nghìn cặp sẽ xảy ra điều gì?
4. Vì sao khoá kéo của một cái áo khoác không gặp rắc rối này?
:::

::: exercise exr:rpl-cut-by-water {level=2 kind=context views=true}
Ở chỗ thứ hai của enzyme, nước cắt chữ cuối cùng ra.

1. Hãy vẽ liên kết cuối cùng của mạch: carbon 3′ của chữ áp chót, oxygen của nó, phosphorus, và oxygen dẫn đến carbon 5′ của chữ cuối cùng.
2. Hãy vẽ nước và hai mũi tên. Liên kết nào phải đứt để còn lại một nhóm OH 3′?
3. Cái gì rời đi: một chữ với một phosphate, hay một chữ với ba phosphate?
4. Hãy so hình của bạn với @fig:rpl-two-magnesiums. Phản ứng nào trong hai phản ứng là phản ứng kia chạy ngược lại? (Cẩn thận!)
:::

## Cho một buổi tối dài

::: exercise exr:rpl-gain-formula {level=3 kind=derivation}
Một đầu đúng đi tiếp với tốc độ $k$ và bị cắt với tốc độ $k_\mathrm{r}$. Một đầu sai đi tiếp với tốc độ $k/s$, trong đó $s$ lớn hơn 1, và bị cắt với tốc độ $k_\mathrm{w}$.

1. Hãy viết phần $L$ của các đầu đúng bị cắt, và phần $P$ của các đầu sai ở lại.
2. Lấy $k_\mathrm{r} = k_\mathrm{w} = c$, tức là chỗ cắt không phân biệt chút nào giữa đúng và sai. Hãy chứng tỏ rằng
$$ P = \frac{1 - L}{1 - L + sL} . $$
3. Với $s = 1000$, $P$ nhỏ đến đâu khi bạn chấp nhận mất 5 phần trăm? Còn 50 phần trăm?
4. Điều này vẫn chạy được dù chỗ cắt đối xử với đầu đúng và đầu sai như nhau. Việc ấy cho bạn biết gì?
:::

::: exercise exr:rpl-price-in-atp {level=3 kind=estimation}
Enzyme cắt ra một trong hai mươi chữ đúng. Để nạp lại một chữ từ một phosphate lên ba, tế bào trả hai ATP.

1. Trong một bản chép của *E. coli*, bao nhiêu chữ đúng bị cắt một cách vô ích?
2. Việc này tốn bao nhiêu ATP?
3. Các chữ của chính bản chép cũng phải được nạp, mỗi chữ hai ATP. Cái giá của lần nhìn thứ hai là phần nào của số ấy?
4. Không có lần nhìn thứ hai, một bản chép có khoảng bốn lỗi, và có nó thì 0,001. Nhiều lỗi không gây hại, một số thì có. Cái giá ấy cao hay thấp? Hãy lập luận bằng một con số.
:::

::: exercise exr:rpl-seventy {level=3 kind=estimation}
Ở 1548 đứa trẻ, người ta tìm thấy 108 778 thay đổi mà cả cha lẫn mẹ đều không có [@jonsson2017].

1. Mỗi đứa trẻ có bao nhiêu thay đổi?
2. Một đứa trẻ nhận 6,2 tỉ cặp từ cha mẹ. Hãy lấy 100 lần chép liên tiếp giữa thế hệ này và thế hệ sau, cho cả cha lẫn mẹ. Con số này là tự đặt ra. Bạn được bao nhiêu lỗi cho một cặp và một lần chép?
3. Hãy so với *E. coli*.
4. Hãy cho hai lí do vì sao với con người, "tỉ lệ cho một lần chép" không phải là một con số.
:::

::: exercise exr:rpl-no-goal {level=3 kind=context}
Một văn bản $N$ chữ được chép, và mỗi chữ sai với xác suất $e$. Khi $e$ nhỏ, phần các bản chép không có lỗi nào là khoảng $2{,}718^{-eN}$.

1. Hãy tính phần này với $N = 100$ và $e = 0{,}01$.
2. Làm như thế với $N = 9{,}28 \times 10^6$, với $e = 10^{-5}$ và với $10^{-10}$.
3. Với một văn bản 6 tỉ chữ, $e$ phải nhỏ đến đâu để một phần ba số bản chép là hoàn hảo?
4. Các sinh vật đầu tiên không có các enzyme của ngày nay. Bạn nói được gì về độ dài văn bản của chúng?
5. $e = 0$ có phải là tốt nhất không? Hãy nghĩ đến điều mà Chương 5 gọi là một đột biến, và đến một thế giới luôn thay đổi.
:::

::: exercise exr:rpl-one-in-ten {level=3 kind=derivation}
Trong mỗi lượt của một mẻ tế bào, cứ mười chuỗi xoắn thì một chuỗi tình cờ không được chép, còn chín chuỗi kia thì được. Lúc bắt đầu có một đơn vị chuỗi xoắn nặng. Sau đó thức ăn là nhẹ.

1. Hãy chứng tỏ rằng lượng DNA sau $n$ lượt là $1{,}9^n$ đơn vị.
2. Hãy chứng tỏ rằng các chuỗi xoắn nặng là $0{,}1^n$ đơn vị.
3. Hãy đếm các *mạch* nặng, và chứng tỏ rằng dải giữa có $2(1 - 0{,}1^n)$ đơn vị.
4. Hãy tính ba phần sau một lượt và sau hai lượt.
5. Sau lượt thứ nhất, dải nặng chưa mất hẳn. Điều này có ủng hộ phương án *nguyên* không? Bạn còn phải thấy điều gì nữa?
:::
