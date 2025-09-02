from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Shain, Comment, ShidoKankei


@login_required
def top(request):
    print("DEBUG: user =", request, " is_authenticated =", request.user.is_authenticated)

    login_user = request.user
    context = {"user": login_user}

    if login_user.shain_type == "1年目":
        # 自分の入社年度をそのまま渡す
        context["nyusha_nendo"] = login_user.nyusha_nendo

    elif login_user.shain_type == "2年目":
        # 自分の入社年度と前年
        context["nyusha_nendo"] = login_user.nyusha_nendo
        context["zen_nendo"] = login_user.nyusha_nendo - 1

    elif login_user.shain_type == "トレーナー":
        trainees = ShidoKankei.objects.filter(trainer=login_user).values_list("trainee", flat=True)
        trainee_info = Shain.objects.filter(shain_id__in=trainees)
        trainee_notes = {}
        for t in trainee_info:
          trainee_notes[t.shain_id] = {
            "name": t.shain_name,
            "nyusha_nendo": t.nyusha_nendo,
          }
          if t.shain_type == "1年目":
            trainee_notes[t.shain_id]["zen_nendo"] = t.nyusha_nendo - 1
            context["trainee_notes"] = trainee_notes
        print("context=", context)

    return render(request, "ojtnote/top.html", context)


@login_required
def ojt_note(request, year, trainee_id):
    trainee = get_object_or_404(Shain, shain_id=trainee_id)
#    trainer = Shidokankei.objects.filter(trainee=trainee_id).value("trainer")
    month = request.GET.get("month")
    trainee_edit = "trainee_edit" in request.GET
    trainer_edit = "trainer_edit" in request.GET

    comments = Comment.objects.filter(
        trainee=trainee,
        nendo=year,
        month=month
    ).order_by("touroku_datetime")

    if request.method == "POST":
        action = request.POST.get("action")

        if trainee_edit or trainer_edit:
            if action == "update":
                # 既存コメントを更新
                for c in comments:
                    val1 = request.POST.get(f"trainee_comment_{c.comment_id}")
                    val2 = request.POST.get(f"trainer_comment_{c.comment_id}")
                    c.trainee_comment = val1
                    c.trainer_comment = val2
                    c.save()

                new_trainee_comments = request.POST.getlist("new_trainee_comment[]")
                new_trainer_comments = request.POST.getlist("new_trainer_comment[]")

                for i in range(len(new_trainee_comments)):
                    trainee_val = new_trainee_comments[i]
                    trainer_val = new_trainer_comments[i]

                    trainee_has_text = (trainee_val is not None and trainee_val.strip() != "")
                    trainer_has_text = (trainer_val is not None and trainer_val.strip() != "")

                    if trainee_has_text or trainer_has_text:
                        Comment.objects.create(
                            nendo=year,
                            month=month,
                            category="進捗状況",
                            trainee_comment=trainee_val,
                            trainer_comment=trainer_val,
                            trainee=trainee,
                            trainer=request.user,
                        )

                # 新規コメント追加
                #Comment.objects.create(
                #    nendo=year,
                #    month=month,
                #   category="到達状況",
                #    trainee_comment=request.POST.get("new_trainee_comment", "") if trainee_edit else "",
                #    trainer_comment=request.POST.get("new_trainer_comment", "") if trainer_edit else "",
                #    trainee=trainee,
                #    trainer=request.user if request.user.shain_type == "トレーナー" else None,
                #)
            elif action == "delete":
            #delete_ids = [int(i) for i in request.POST.getlist("delete_ids")]
              delete_ids = request.POST.getlist("delete_ids")
              Comment.objects.filter(comment_id__in=delete_ids).delete()


    comments = Comment.objects.filter(
        trainee=trainee,
        nendo=year,
        month=month
    ).order_by("touroku_datetime")



    empty_exists = comments.filter(
        trainee_comment="",
        trainer_comment=""
    ).exists()


    context = {
        "trainee": trainee,
        "year": year,
        "month": month,
        "months":range(1, 13),
        "comments": comments,
        "trainee_edit": trainee_edit,
        "trainer_edit": trainer_edit,
        "user": request.user,
        "empty_exists": empty_exists,
    }
    return render(request, "ojtnote/ojt_note.html", context)

