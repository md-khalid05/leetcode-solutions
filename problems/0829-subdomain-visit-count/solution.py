class Solution:
    def subdomainVisits(self, cpdomains: List[str]) -> List[str]:

        count = {}

        for domain in cpdomains:

            visits, name = domain.split()

            visits = int(visits)

            parts = name.split('.')

            for i in range(len(parts)):

                subdomain = '.'.join(parts[i:])

                count[subdomain] = count.get(subdomain, 0) + visits

        result = []

        for domain, visits in count.items():
            result.append(str(visits) + " " + domain)

        return result
