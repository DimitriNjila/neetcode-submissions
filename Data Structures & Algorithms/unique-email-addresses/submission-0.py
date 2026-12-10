class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:

        # based on my understanding, the problem gives us email addresses which have some quirky tweaks. Based on the defined rules, some of these adresses actually simplify to the same thing. for example, dimitri.njila@gmail.com and dimitrinjila@gmail.com map to the same thing. so that is only one distinct address. Essentially, the way I am thinking of this is I process each address based on the rules, and then return the number of keys in the hashmap. Now i looke at the solution prereqs and saw a hashset can actually be used hear. I guess anytime I hear unique -> hashset!

        import re

        unique_emails = {}

        for email in emails:
            normalized_email = re.sub(r"\+[^@]*|(?=\S*@)\.", "", email)

            if normalized_email in unique_emails:
                unique_emails[normalized_email] += 1
            else: 
                unique_emails[normalized_email] = 1

        return len(unique_emails)







        