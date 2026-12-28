---
title: Danh sách không phải là phân tử của bạn
source: content/Q2-computational-chemistry/12-how-wrong-is-it/04-the-list-is-not-your-molecule.md
source_hash: "a2296aba"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bài báo nói rằng một phương pháp tốt đến 3 kJ/mol. Nó tốt đến 3 kJ/mol với các phân tử của bài báo. Trong mục này bạn học cách hỏi xem phân tử của mình có thuộc số đó không.

## Trong hộp có gì {#sec:err-in-the-box}

Một cửa hàng giày cho hai mươi người thử loại đế mới, và ai cũng hài lòng. Đó là hai mươi người trẻ tập chạy, vào mùa hè. Bạn có mua đôi giày ấy cho ông của bạn để đi mùa đông không?

::: definition def:err-benchmark (Bộ dữ liệu chuẩn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bộ dữ liệu chuẩn** là một danh sách phân tử hay phản ứng, mỗi thứ kèm một con số đáng tin, và nhiều phương pháp được thử trên đó theo cùng một cách.
:::

Những bộ như vậy đã lớn lên nhiều. Một bộ sưu tập có 1505 năng lượng, và các tác giả của nó đã chạy 217 dạng phiếm hàm trên đó [@goerigk2017]. Một bộ mới hơn có 137 bộ con với 8377 mục [@liang2025]. Bảng của chương này có 643 phân tử. Nhưng cỡ lớn không phải là điều chính. Điều quan trọng là trong đó có gì, và không có gì.

::: figure fig:err-in-a-list {fig=q2-12-what-is-in-a-list width=1}
74 phân tử của chúng ta, xếp theo loại. Những ô trống là những câu hỏi mà danh sách chưa bao giờ được hỏi.
:::

Danh sách của chúng ta có sáu loại chứa carbon, hydrogen và oxygen. Nó không có nitrogen, không có acid, không có ion, không có phân tử nào mang hai nhóm có thể chạm vào nhau, và không có gì dài hơn mười hai nguyên tử carbon. Cả cái bảng thì rộng hơn, nhưng nó cũng không có ion nào: mọi phân tử của nó đều trung hoà [@mobley2014]. Danh sách không nói rằng chương trình kém với ion. Nó không nói gì cả, và trong một bảng số thì "không nói gì" trông y hệt như "ổn".

## Trung bình qua nhiều loại {#sec:err-lists-hide}

Hãy quay lại @fig:err-points-and-line. MAE 3,0 kJ/mol thuộc về cả 74 phân tử gộp lại. Bây giờ hãy chia nó ra.

| Loại | Số phân tử | ME | MAE | Tệ nhất |
| --- | ---: | ---: | ---: | ---: |
| alkane | 10 | +1,5 | 1,5 | 2,6 |
| alkene | 10 | +4,2 | 4,2 | 4,6 |
| benzene mang mạch nhánh | 7 | +0,4 | 0,5 | 0,8 |
| alcohol | 15 | +6,0 | 6,0 | 6,7 |
| ketone | 11 | +0,6 | 0,9 | 1,5 |
| ester | 21 | −2,8 | 2,9 | 5,5 |

::: figure fig:err-lists-hide {fig=q2-12-mean-over-lists-hides width=1}
Sai số của cả 74 phân tử, từng loại một. Nét đứt là sai số tuyệt đối trung bình của cả danh sách. Nó không hợp với loại nào, trừ một loại.
:::

Chương trình tuyệt vời với benzene và các mạch nhánh của nó, và kém hơn thế hơn mười lần với alcohol. Con số 3,0 không mô tả cái nào trong hai cái đó. Nó mô tả việc chúng tôi tình cờ bỏ vào danh sách bao nhiêu phân tử của mỗi loại. Với ít ester hơn và nhiều alcohol hơn, cũng chương trình ấy sẽ có MAE bằng 4.

Vậy ở đây có thứ để giành lấy. Gần như toàn bộ sai số thuộc về *loại* chứ không thuộc về phân tử. Với mỗi phân tử, hãy lấy sai số trung bình của các phân tử khác cùng loại rồi trừ đi. Sai số tuyệt đối trung bình giảm từ 3,0 xuống 0,7 kJ/mol. Không ai phải đụng vào chương trình. Chúng ta chỉ dùng điều mà danh sách biết.

Nhưng hãy dừng ở đây một lát. Làm thế có công bằng không?

## Xin hai danh sách {#sec:err-two-lists}

Nó công bằng chỉ vì một lí do: chúng ta đã lấy *các phân tử khác*. Nếu một phân tử góp phần làm ra hiệu chỉnh của chính mình thì nó tự chấm bài thi của mình. Với bảy đến hai mươi phân tử khác thì chuyện này nhỏ, 0,66 thay vì 0,71 kJ/mol. Với một mô hình uốn nắn được nhiều thì nó không nhỏ chút nào. Một mô hình có mười số tự do có thể đi qua đúng mười phân tử mà vô dụng với phân tử thứ mười một, như bạn đã biết từ các phép khớp ở F5.

Điều tương tự xảy ra cả khi không khớp gì. Hãy thử năm mươi phiếm hàm trên mười lăm phản ứng rồi chọn cái tốt nhất. MAE của nó trông đẹp, một phần vì nó tốt *thật*, một phần vì nó gặp may với mười lăm phản ứng này. Khi bạn rời danh sách, may mắn ở lại phía sau.

::: law law:err-two-lists (Một danh sách để chọn, một danh sách để phán xét) {lean="none: một quy tắc làm việc; lí do là số tốt nhất trong nhiều số phân tán thì thấp hơn trung bình của chính nó"}
Hãy chọn hay chỉnh một phương pháp bằng một danh sách, và nêu sai số của nó từ một danh sách khác không góp phần vào việc chọn.
:::

Với một danh sách nhỏ, có một cách rẻ để có hai danh sách. Bỏ một phân tử ra, làm cả công việc với các phân tử còn lại, rồi thử trên phân tử đã bỏ ra. Sau đó làm như vậy với phân tử kế tiếp. Con số 0,7 kJ/mol của chúng ta được làm ra theo cách này, và @sec:err-next-one sẽ dùng lại nó.

## Phân tử của tôi có trong đó không? {#sec:err-is-mine-in}

Không công thức nào quyết định được điều này. Nhưng một tờ giấy kẻ ô thì giúp được. Hãy chọn hai con số mà bạn nghĩ là có ảnh hưởng đến sai số, đặt mỗi phân tử của danh sách lên giấy thành một điểm, rồi đặt phân tử của mình lên.

::: figure fig:err-outside {fig=q2-12-your-molecule-outside width=1}
74 phân tử theo số nguyên tử nặng và số nguyên tử O và N. Nhiều phân tử nằm chung một điểm. Alanine nằm ngoài đám mây, và trong nước nó mang hai điện tích, điều mà không phân tử nào của danh sách có.
:::

Alanine, phân tử trong nghiên cứu của chúng ta, có sáu nguyên tử nặng, một cỡ bình thường ở đây. Nó có ba nguyên tử O và N, mà không phân tử nào của danh sách có hơn hai. Nó lại có một nhóm acid, một nhóm amine, và trong nước thì có một cặp điện tích. Nếu bạn lấy số 3,0 kJ/mol của danh sách này cho alanine trong nước, không ai có thể nói là nó sai. Nó không có nghĩa gì cả.

Vậy bạn làm gì? Có ba việc làm được.

- *Tìm một danh sách gần hơn.* Có thể đã có một bộ chứa các amino acid.
- *Tự làm một danh sách nhỏ.* Hãy tính năm phân tử giống phân tử của bạn mà ai đó đã có giá trị đo.
- *Leo lên.* Hãy tính chính phân tử của bạn thêm một lần bằng một phương pháp tốt hơn, và coi khoảng chênh là một dấu hiệu của sai số. @sec:err-alanine-bar làm việc này.

::: figure fig:err-speaks-check {fig=q2-12-check-does-it-speak width=1}
Bốn danh sách và bốn câu hỏi. Ở những cặp nào thì danh sách nói được về câu hỏi?
:::

::: check chk:err-list
1. Hãy trả lời câu hỏi của @fig:err-speaks-check cho bốn cặp.
2. Một phương pháp đã được khớp với 40 phân tử và có MAE là 1 kJ/mol trên chúng. Bạn hỏi tác giả điều gì?
3. Hãy dùng bảng của mục này. ME của một danh sách gồm 30 alcohol và 10 ester sẽ là bao nhiêu?
4. Vì sao việc bỏ từng phân tử ra không giúp được gì nếu mọi phân tử của danh sách là alkane còn phân tử của bạn là một alcohol?
:::
