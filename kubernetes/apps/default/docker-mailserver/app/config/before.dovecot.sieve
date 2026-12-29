require ["envelope", "fileinto", "mailbox", "subaddress", "vnd.dovecot.execute"];

if envelope :detail "to" "paperless" {
  if execute :pipe "paperless-import" {
    fileinto :create "Paperless";
  } else {
    keep;
  }
  stop;
}
