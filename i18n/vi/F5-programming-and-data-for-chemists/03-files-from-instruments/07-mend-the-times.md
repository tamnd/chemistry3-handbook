---
title: Sửa các thời điểm
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/07-mend-the-times.md
source_hash: 8d40a09a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bài thực hành này không cần cốc cũng không cần nước. Bạn nhận ba tệp đúng như khi chúng rời phòng thí nghiệm, với mọi lỗi của chúng, và cuối cùng có ba tệp sạch cùng một trang giấy nói bạn đã làm gì. Nếu không có máy tính, hãy làm năm bước đầu với các kết quả in ra trong chương này và với hình bên dưới. Đó là phần lớn của công việc.

## Ba tệp, 76 lỗi {#sec:fil-data-lab}

Các tệp nằm trong thư mục `data/F5/frere-raw/raw` ở kho mã của cuốn sách này: `vo201.csv`, `vo401.csv` và `vo604.csv`. Một enzyme mở một vòng trong phân tử phẩm màu, màu thay đổi, và thiết bị đo độ hấp thụ [@frere2023]. Con số trong tên có liên quan đến lượng phẩm màu lúc đầu. Mọi việc ở đây đều là làm việc với con số.

:::: lab lab:fil-mend-the-times (Sửa các thời điểm) {kind=data data=frere-raw}

**Việc của bạn.**

1. **Nhìn.** Trả lời sáu câu hỏi của @alg:fil-look-first cho từng tệp. Ghi số dòng, và các số đo bắt đầu và kết thúc ở đâu.
2. **Đoán trước.** Thời điểm cuối của `vo401.csv` được ghi là `1.325.000`. Theo bạn, nó vốn là bao nhiêu? Theo @eq:fil-lines, phải có bao nhiêu số đo nếu thiết bị cứ nửa giây đo một lần? Hãy đếm chúng.
3. **Tìm.** Những thời điểm nào bị hỏng? Hãy đưa ra một quy tắc tìm được chúng mà không tìm nhầm thời điểm nào khác. Thử quy tắc ấy với dòng số đầu tiên và dòng số cuối cùng.
4. **Nghĩ ra một cái bẫy.** Quy tắc của bạn có "sửa" cả một thời điểm vốn đã đúng không? Hãy tìm một thời điểm như vậy trong ba tệp. Rồi bịa ra một tệp mà quy tắc ấy làm sai.
5. **Sửa bằng tay, trong một bản sao.** Lấy năm thời điểm cuối của `vo201.csv`. Sau khi sửa chúng là bao nhiêu, và các bước giữa chúng dài bao nhiêu giây?
6. **Để một chương trình làm.** Hãy viết chương trình của riêng bạn, hoặc đọc chương trình của chúng tôi trong `examples/F5/cmd/03-mend`, từng dòng một. Trong mỗi tệp, nó đã sửa thời điểm bao nhiêu lần?
7. **Chứng minh.** Chương trình kiểm tra gì trước khi ghi ra một bảng? Hãy bỏ một dấu chấm khỏi một thời điểm lành trong một *bản sao* của tệp thô. Chuyện gì phải xảy ra khi chương trình gặp nó?
8. **So các đoạn cuối.** Mỗi tệp có một dòng `final`. Hãy đặt số đo cuối cùng và giá trị cuối của mỗi lần đo cạnh nhau.

::::

**Trang "những gì tôi không chạm vào".** Đây là nửa thứ hai của câu trả lời, và là nửa mà phần lớn mọi người quên. Hãy lập danh sách những thứ bạn thấy lạ mà vẫn để nguyên. Với mỗi thứ, hãy viết vì sao.

## Bạn nên tìm thấy gì {#sec:fil-data-lab-answer}

| | `vo201` | `vo401` | `vo604` |
| --- | --: | --: | --: |
| Số dòng trong tệp | 145 | 172 | 155 |
| Số các số đo | 133 | 160 | 143 |
| Thời điểm cuối, như trong tệp | `1.100.000` | `1.325.000` | `1.183.333` |
| Thời điểm cuối, tính bằng s | 66,0 | 79,5 | 71,0 |
| Số thời điểm bị hỏng | 13 | 40 | 23 |
| Giá trị cuối, như trong tệp | `0,217` | `0,422` | `0,65` |

Hãy đếm các thời điểm bị hỏng theo một cách khác. Thiết bị đo từ 0 trở đi, mỗi giây hai lần, nên có 120 số đo trước khi hết phút đầu tiên. Những số ấy không bao giờ bị hỏng. Mọi số khác đều bị: $133 - 120 = 13$, $160 - 120 = 40$ và $143 - 120 = 23$. Tệp nào cũng khớp.

Ở câu 4, trong các tệp này không có bẫy, vì thời điểm nào chỉ có một dấu chấm thì không bị chạm đến. Nhưng hãy nghĩ đến một tệp có thời gian tính bằng giây, trong đó ai đó viết 1.200.000 cho một triệu hai trăm nghìn. Quy tắc của chúng ta sẽ biến nó thành 1,2 trong im lặng, nếu không có phép kiểm tra các bước. Với câu 7: mất dấu chấm thì `0.991667` thành `0991667`. Chương trình đọc coi đó là một con số tốt, 991 667. Khi ấy bước trước nó khác xa nửa giây, nên chương trình dừng lại, nói ra hàng nào và bước bao nhiêu, và không ghi bảng nào.

Trang của chính chúng tôi về những thứ không chạm vào có năm điểm. Ngày `08-12-20` giữ nguyên, vì chúng tôi không biết thứ tự của nó. Tên người vận hành để trống thì vẫn trống. Hai chữ "Ordinate" (tung độ) và "Abscissa" (hoành độ) ở nguyên chỗ của chúng, dù chúng tôi nghĩ chúng đã đổi chỗ cho nhau. Giá trị cuối giữ dấu phẩy thập phân của nó, trong phần đầu. Và chúng tôi không bỏ số đo nào, kể cả số nằm hơi lệch so với những số bên cạnh.

**Hãy nhìn lại cả chính mình.** Sau bước 3, bạn chắc đến đâu là đã tìm thấy hết? Bạn đã đếm, hay bạn đã cuộn màn hình? Nếu bạn cuộn, bạn gặp may vì lỗi này rất dễ thấy.

**Thay đổi một điều.** Giá trị cuối cho biết phản ứng rốt cuộc đi xa đến đâu. Với mỗi tệp, hãy tính xem đến số đo cuối cùng lần đo đã đi được bao xa: $(A_\text{cuối} - A_\text{đầu})/(A_\text{final} - A_\text{đầu})$. Lần đo nào bị dừng sớm nhất? (Chúng tôi tính được 65, 64 và 51 phần trăm, vậy đó là `vo604`.)
