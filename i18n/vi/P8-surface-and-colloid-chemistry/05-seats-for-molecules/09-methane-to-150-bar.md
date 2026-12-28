---
title: Methane đến 150 bar
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/09-methane-to-150-bar.md
source_hash: c565c22c
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã làm các phép khớp. Chưa ai làm bài thực hành này với bút chì và đồng hồ.

Butane cho một đường cong không bao giờ kết thúc. Đây là một đường cong uốn rõ từ lâu trước điểm cuối của nó. Nhưng nó có một câu hỏi riêng: bạn có tin được các điểm không?

::: lab lab:sts-methane-to-150-bar (Methane đến 150 bar) {kind=data data=P8/methane-on-mof5 materials=none}

Bảng có 13 trong 26 điểm của methane trên MOF-5 ở 298 K [@pygaps2026]. Đây là bài thực hành với những con số trên giấy. Người đọc không thao tác với chất khí nén nào.

| Áp suất, bar | Lượng giữ được, mmol/g | Áp suất, bar | Lượng giữ được, mmol/g |
| ---: | ---: | ---: | ---: |
| 1 | 0,438 | 60 | 16,80 |
| 5 | 2,208 | 70 | 17,80 |
| 10 | 4,389 | 80 | 18,68 |
| 20 | 8,370 | 100 | 19,98 |
| 30 | 11,49 | 120 | 20,93 |
| 40 | 13,79 | 150 | 21,99 |
| 50 | 15,51 | | |

1. *Đoán trước.* Tinh thể này đầy ở lượng giữ được nào? Tôi nghĩ là ______ mmol/g.
2. Đoạn đầu thẳng đến áp suất nào? Chia $n$ cho $p$ ở mỗi điểm, rồi đánh dấu điểm đầu tiên mà tỉ số thấp hơn giá trị đầu của nó quá 5 phần trăm.
3. Đọc $n_\mathrm{m}K$ từ đoạn thẳng.
4. Vẽ $p/n$ theo $p$ cho *mọi* điểm. Đó có phải là một đường thẳng không? Hãy khớp bằng mắt ở nửa trên, từ 50 bar trở lên. $n_\mathrm{m}$ và $K$ bằng bao nhiêu?
5. Nhân hai con số của bước 4 với nhau. Bạn có được lại con số của bước 3 không? Phải được, nếu một định luật đúng từ 0 đến 150 bar.
6. Một gam MOF-5 ở 150 bar: nó giữ bao nhiêu gam methane?
7. Tệp cho lượng giữ được ở 1 bar với mười hai chữ số, và mọi áp suất đều là số tròn. Điều này cho biết gì về các điểm? Bạn còn tin những kết quả nào của mình?
:::

## Bạn phải tìm thấy gì {#sec:sts-lab-methane}

Hãy che phần này cho đến khi bạn đã trả lời câu 7.

*Đoạn thẳng.* Tỉ số $n/p$ là 0,438 ở 1 bar, 0,442 ở 5, 0,439 ở 10 và 0,419 ở 20 bar. Ở 30 bar, nó là 0,383, và đây là giá trị đầu tiên thấp hơn hẳn. Vậy đoạn đầu thẳng cho đến gần 20 bar, và $n_\mathrm{m}K = 0{,}44$ mmol/g trên một bar.

*Nửa trên.* Từ 50 bar trở lên, đồ thị của $p/n$ là một đường thẳng mà không ai kẻ đẹp hơn được, với $R^2 = 0{,}99996$. Nó cho $n_\mathrm{m} = 27{,}7$ mmol/g và $K = 0{,}0256$ trên một bar.

*Và bây giờ là phép thử.* $27{,}7\times0{,}0256 = 0{,}71$. Đoạn thẳng nói 0,44. Vậy cái định luật hoàn hảo từ 50 bar trở lên thì ở 1 bar sai hơn một nửa. Cho áp suất 10 bar vào, nó ra 5,7 trong khi bảng có 4,4. Đường cong bắt đầu *thoải* hơn mức Langmuir cho phép. Về sau nó lên nhanh hơn. Đó là dấu của giả thiết thứ ba: những vị khách đầu tiên giúp những khách kế tiếp một chút. Trong các lỗ rộng của MOF-5, một phân tử methane gặp thành lỗ, và khi có đủ đông thì gặp cả những phân tử methane khác.

*Lượng methane.* 22,0 mmol là $0{,}0220\times16{,}04 = 0{,}35$ g methane trong một gam tinh thể.

*Các điểm.* Không máy đo nào cho áp suất tròn và mười hai chữ số. Chúng tôi nghĩ rằng một chương trình đã tính ra chúng hoặc đọc chúng từ một đường cong đã khớp. Vậy ở đây $R^2 = 0{,}99996$ không cho biết gì về tự nhiên. Một công thức đồng ý với một công thức. Điều còn lại là bài luyện tập: *một định luật phải đúng ở cả hai đầu, và một đầu đẹp không chứng minh được gì.*

## Không thành công? {#sec:sts-methane-not}

*Đường ở bước 4 trông thẳng ngay từ 0.* Hãy vẽ nó to hơn. Những điểm đầu, dưới 20 bar, nằm gần như ngang ở 2,28. Đường thẳng của những điểm còn lại sẽ gặp trục ở 1,41.

*Bạn tìm ra 31 mmol/g.* Vậy là bạn đã dùng mọi điểm. Lại là nhân chứng thứ ba.

## Thay đổi một điều {#sec:sts-methane-change}

Cũng chất rắn ấy giữ 0,181; 0,976; 2,17; 8,79; 13,1; 16,3 và 19,9 mmol/g ethane ở 0,1; 0,5; 1; 3; 5; 10 và 50 bar. Hãy tính $n/p$ cho mỗi điểm. Lúc đầu tỉ số *tăng*. Các phân tử ethane làm gì với nhau?
