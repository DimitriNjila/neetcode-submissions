class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:

        # local, before @, domain after @./ Emails could contain '.' and '+'. if we encounter '.', ignore it. if we encounter a '+', we ignore everything that comes after it. so are given a list of emails, and we want to find the number of unique email addresses which receive mail. The rules above do not apply to the domain, meaning whatever is in the domain remains.
        # testemail@neetcode.com, testemail@neetcode.com, testemail@nee.tcode.com => 2 distinct email addresses. 

        # traverse through the list of emails, process them to simplify them on their simplest form, and then we add them. 

        # for each email address:
        # process email, once processed, we simply add it to our set. because the set set.add() already handles dupes, we have nothing else to do. 


        uniqueEmails = set()

        for email in emails:
            local, domain = email.split('@')
            local = local.split('+')[0].replace('.', '')
            normalized_email = local + domain
            print(normalized_email)
            uniqueEmails.add(normalized_email)
        return len(uniqueEmails)
            
            









        